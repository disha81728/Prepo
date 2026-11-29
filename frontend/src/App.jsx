import { Routes, Route } from 'react-router-dom'
import Navbar from './components/Navbar'
import AlarmBanner from './components/AlarmBanner'
import Dashboard from './pages/Dashboard'
import DailyQuestions from './pages/DailyQuestions'
import QuestionView from './pages/QuestionView'
import MockInterview from './pages/MockInterview'
import MistakeJournal from './pages/MistakeJournal'
import Progress from './pages/Progress'
import Settings from './pages/Settings'

export default function App() {
  return (
    <div className="min-h-screen flex flex-col bg-[#13111c] text-[#f7f7f8] font-sans">
      <Navbar />
      <main className="flex-1 w-full">
        <div className="max-w-[1160px] mx-auto px-4">
          <AlarmBanner />
        </div>
        <Routes>
          <Route path="/" element={<Dashboard />} />
          <Route path="/daily" element={<div className="max-w-[1160px] mx-auto px-4 py-8"><DailyQuestions /></div>} />
          <Route path="/question/:id" element={<div className="max-w-[1320px] mx-auto px-4 py-6"><QuestionView /></div>} />
          <Route path="/mock" element={<div className="max-w-[1160px] mx-auto px-4 py-8"><MockInterview /></div>} />
          <Route path="/journal" element={<div className="max-w-[1160px] mx-auto px-4 py-8"><MistakeJournal /></div>} />
          <Route path="/progress" element={<div className="max-w-[1160px] mx-auto px-4 py-8"><Progress /></div>} />
          <Route path="/settings" element={<div className="max-w-[1160px] mx-auto px-4 py-8"><Settings /></div>} />
        </Routes>
      </main>
    </div>
  )
}
