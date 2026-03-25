import { Suspense } from "react";
import { Loader2 } from "lucide-react";
import ReportsClient from "./ReportsClient";

function ReportsLoading() {
  return (
    <div className="flex items-center justify-center py-32">
      <Loader2 className="h-8 w-8 animate-spin text-accent-blue" />
    </div>
  );
}

export default function ReportsPage() {
  return (
    <Suspense fallback={<ReportsLoading />}>
      <ReportsClient />
    </Suspense>
  );
}
