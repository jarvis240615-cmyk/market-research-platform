import uuid
from datetime import datetime, timezone, timedelta

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy import func

from app.database import get_db
from app.models import PipelineJob, Report, PipelineStatus, ReportStatus
from app.schemas import (
    PipelineGenerateRequest, PipelineJobResponse, PipelineStatsResponse,
)
from app.auth import get_current_admin

router = APIRouter(prefix="/pipeline", tags=["pipeline"], dependencies=[Depends(get_current_admin)])


@router.post("/generate", response_model=PipelineJobResponse, status_code=status.HTTP_201_CREATED)
def generate_report(
    payload: PipelineGenerateRequest,
    db: Session = Depends(get_db),
):
    report = db.query(Report).filter(Report.id == payload.report_id).first()
    if not report:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Report not found")

    active_job = (
        db.query(PipelineJob)
        .filter(
            PipelineJob.report_id == report.id,
            PipelineJob.status.in_([PipelineStatus.queued, PipelineStatus.running]),
        )
        .first()
    )
    if active_job:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Report already has an active pipeline job")

    job = PipelineJob(
        report_id=report.id,
        status=PipelineStatus.queued,
        stage="scoping",
        progress=0,
    )
    db.add(job)
    report.status = ReportStatus.generating
    db.commit()
    db.refresh(job)

    from app.tasks.report_pipeline import generate_report_task
    task = generate_report_task.delay(str(report.id), str(job.id))

    job.celery_task_id = task.id
    db.commit()
    db.refresh(job)

    return job


@router.get("/jobs", response_model=list[PipelineJobResponse])
def list_jobs(db: Session = Depends(get_db)):
    jobs = (
        db.query(PipelineJob)
        .order_by(PipelineJob.created_at.desc())
        .limit(100)
        .all()
    )
    return jobs


@router.get("/jobs/{id}", response_model=PipelineJobResponse)
def get_job(id: uuid.UUID, db: Session = Depends(get_db)):
    job = db.query(PipelineJob).filter(PipelineJob.id == id).first()
    if not job:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Job not found")
    return job


@router.post("/jobs/{id}/retry", response_model=PipelineJobResponse)
def retry_job(id: uuid.UUID, db: Session = Depends(get_db)):
    job = db.query(PipelineJob).filter(PipelineJob.id == id).first()
    if not job:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Job not found")
    if job.status != PipelineStatus.failed:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Only failed jobs can be retried")

    job.status = PipelineStatus.queued
    job.stage = "scoping"
    job.progress = 0
    job.error_message = None
    job.started_at = None
    job.completed_at = None
    db.commit()
    db.refresh(job)

    report = db.query(Report).filter(Report.id == job.report_id).first()
    if report:
        report.status = ReportStatus.generating
        db.commit()

    from app.tasks.report_pipeline import generate_report_task
    task = generate_report_task.delay(str(job.report_id), str(job.id))

    job.celery_task_id = task.id
    db.commit()
    db.refresh(job)

    return job


@router.get("/stats", response_model=PipelineStatsResponse)
def pipeline_stats(db: Session = Depends(get_db)):
    total_reports = db.query(Report).count()
    pending_jobs = (
        db.query(PipelineJob)
        .filter(PipelineJob.status.in_([PipelineStatus.queued, PipelineStatus.running]))
        .count()
    )

    today_start = datetime.now(timezone.utc).replace(hour=0, minute=0, second=0, microsecond=0)

    failed_today = (
        db.query(PipelineJob)
        .filter(
            PipelineJob.status == PipelineStatus.failed,
            PipelineJob.completed_at >= today_start,
        )
        .count()
    )
    completed_today = (
        db.query(PipelineJob)
        .filter(
            PipelineJob.status == PipelineStatus.completed,
            PipelineJob.completed_at >= today_start,
        )
        .count()
    )

    return PipelineStatsResponse(
        total_reports=total_reports,
        pending_jobs=pending_jobs,
        failed_today=failed_today,
        completed_today=completed_today,
    )
