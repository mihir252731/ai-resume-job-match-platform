import { Route, Routes } from "react-router-dom";
import { Layout } from "./components/Layout";
import { DashboardPage } from "./pages/DashboardPage";
import { HistoryPage } from "./pages/HistoryPage";
import { JobDescriptionPage } from "./pages/JobDescriptionPage";
import { ResultPage } from "./pages/ResultPage";
import { TalentIntelligencePage } from "./pages/TalentIntelligencePage";
import { UploadResumePage } from "./pages/UploadResumePage";

export default function App() {
  return (
    <Routes>
      <Route element={<Layout />}>
        <Route path="/" element={<DashboardPage />} />
        <Route path="/upload" element={<UploadResumePage />} />
        <Route path="/job-description" element={<JobDescriptionPage />} />
        <Route path="/talent-intelligence" element={<TalentIntelligencePage />} />
        <Route path="/results/:id" element={<ResultPage />} />
        <Route path="/history" element={<HistoryPage />} />
      </Route>
    </Routes>
  );
}
