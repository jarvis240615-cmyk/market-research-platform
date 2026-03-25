import resend
from app.config import settings

resend.api_key = settings.RESEND_API_KEY

FROM_EMAIL = "MarketPulse <reports@marketpulse.ai>"


def send_purchase_confirmation(user_email: str, report_title: str, download_url: str) -> None:
    try:
        resend.Emails.send({
            "from": FROM_EMAIL,
            "to": [user_email],
            "subject": f"Your Report is Ready: {report_title}",
            "html": f"""
            <div style="font-family: Arial, sans-serif; max-width: 600px; margin: 0 auto;">
                <h1 style="color: #1a1a2e;">Thank you for your purchase!</h1>
                <p>Your market research report <strong>{report_title}</strong> is ready for download.</p>
                <p>
                    <a href="{download_url}"
                       style="display: inline-block; background-color: #0066ff; color: white;
                              padding: 12px 24px; text-decoration: none; border-radius: 6px;">
                        Download Report
                    </a>
                </p>
                <p style="color: #666; font-size: 14px;">
                    This link expires in 48 hours. You can also download from your dashboard.
                </p>
                <hr style="border: none; border-top: 1px solid #eee; margin: 24px 0;">
                <p style="color: #999; font-size: 12px;">MarketPulse - Market Research Reports</p>
            </div>
            """,
        })
    except Exception as e:
        print(f"Failed to send purchase confirmation email: {e}")


def send_welcome(user_email: str, user_name: str) -> None:
    display_name = user_name or "there"
    try:
        resend.Emails.send({
            "from": FROM_EMAIL,
            "to": [user_email],
            "subject": "Welcome to MarketPulse!",
            "html": f"""
            <div style="font-family: Arial, sans-serif; max-width: 600px; margin: 0 auto;">
                <h1 style="color: #1a1a2e;">Welcome, {display_name}!</h1>
                <p>Thank you for joining MarketPulse. We provide comprehensive market research reports
                   covering technology, healthcare, energy, and many more industries.</p>
                <p>
                    <a href="{settings.FRONTEND_URL}/reports"
                       style="display: inline-block; background-color: #0066ff; color: white;
                              padding: 12px 24px; text-decoration: none; border-radius: 6px;">
                        Browse Reports
                    </a>
                </p>
                <hr style="border: none; border-top: 1px solid #eee; margin: 24px 0;">
                <p style="color: #999; font-size: 12px;">MarketPulse - Market Research Reports</p>
            </div>
            """,
        })
    except Exception as e:
        print(f"Failed to send welcome email: {e}")


def send_subscription_confirmation(user_email: str, plan: str) -> None:
    plan_display = plan.capitalize()
    try:
        resend.Emails.send({
            "from": FROM_EMAIL,
            "to": [user_email],
            "subject": f"Subscription Confirmed: {plan_display} Plan",
            "html": f"""
            <div style="font-family: Arial, sans-serif; max-width: 600px; margin: 0 auto;">
                <h1 style="color: #1a1a2e;">Subscription Active!</h1>
                <p>Your <strong>{plan_display}</strong> plan is now active.</p>
                <p>You can now access reports according to your plan limits.
                   Visit your dashboard to start downloading reports.</p>
                <p>
                    <a href="{settings.FRONTEND_URL}/dashboard"
                       style="display: inline-block; background-color: #0066ff; color: white;
                              padding: 12px 24px; text-decoration: none; border-radius: 6px;">
                        Go to Dashboard
                    </a>
                </p>
                <hr style="border: none; border-top: 1px solid #eee; margin: 24px 0;">
                <p style="color: #999; font-size: 12px;">MarketPulse - Market Research Reports</p>
            </div>
            """,
        })
    except Exception as e:
        print(f"Failed to send subscription confirmation email: {e}")
