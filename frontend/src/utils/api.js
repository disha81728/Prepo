import axios from 'axios'

const rawBaseUrl = (import.meta.env.VITE_API_URL || '/api').trim().replace(/\/+$/, '')

const api = axios.create({
  baseURL: rawBaseUrl || '/api',
  timeout: 30000,
  headers: {
    'Content-Type': 'application/json',
  },
})

export const getHealth = async () => {
  const { data } = await api.get('/')
  return data
}

export const startSession = async () => {
  const { data } = await api.post('/start-session')
  return data
}

export const getDailyQuestions = async () => {
  const { data } = await api.get('/daily-questions')
  return data
}

export const getAllQuestions = async (params = {}) => {
  const { data } = await api.get('/questions', { params })
  return data
}

export const generateQuestions = async (
  category = 'Mixed',
  difficulty = 'Mixed',
  count = 3,
  addToToday = true
) => {
  const { data } = await api.post('/generate-questions', {
    category,
    difficulty,
    count,
    add_to_today: addToToday,
  })
  return data
}

export const getQuestionById = async (questionId) => {
  const { data } = await api.get(`/questions/${questionId}`)
  return data
}

export const runCode = async (questionId, code, language = 'python') => {
  const { data } = await api.post('/run-code', {
    question_id: String(questionId),
    code,
    language,
  })
  return data
}

export const submitCode = async (
  questionId,
  code,
  language = 'python',
  timeTakenSeconds = 0,
  hintsUsed = 0
) => {
  const { data } = await api.post('/submit-code', {
    question_id: String(questionId),
    code,
    language,
    time_taken_seconds: timeTakenSeconds,
    hints_used: hintsUsed,
  })
  return data
}

export const submitMCQ = async (
  questionId,
  selectedAnswer,
  timeTakenSeconds = 0,
  hintsUsed = 0
) => {
  const { data } = await api.post('/submit-mcq', {
    question_id: String(questionId),
    selected_answer: String(selectedAnswer),
    time_taken_seconds: timeTakenSeconds,
    hints_used: hintsUsed,
  })
  return data
}

export const submitTheory = async (
  questionId,
  userAnswer,
  timeTakenSeconds = 0,
  hintsUsed = 0
) => {
  const { data } = await api.post('/submit-theory', {
    question_id: String(questionId),
    user_answer: userAnswer,
    time_taken_seconds: timeTakenSeconds,
    hints_used: hintsUsed,
  })
  return data
}

export const getHint = async (questionId, hintLevel = 1, currentCode = '', userQuestion = '') => {
  const { data } = await api.post('/get-hint', {
    question_id: String(questionId),
    hint_level: hintLevel,
    current_code: currentCode,
    user_question: userQuestion,
  })
  return data
}

export const markComplete = async (questionId) => {
  const { data } = await api.post('/mark-complete', {
    question_id: String(questionId),
  })
  return data
}

export const getProgress = async () => {
  const { data } = await api.get('/progress')
  return data
}

export const getStreak = async () => {
  const { data } = await api.get('/streak')
  return data
}

export const getWeeklyReport = async () => {
  const { data } = await api.get('/weekly-report')
  return data
}

export const getConcepts = async () => {
  const { data } = await api.get('/concepts')
  return data
}

export const getMistakes = async () => {
  const { data } = await api.get('/mistakes')
  return data
}

export const addMistake = async (payload) => {
  const { data } = await api.post('/add-mistake', payload)
  return data
}

export const updateMistake = async (id, payload) => {
  const { data } = await api.put(`/mistakes/${id}`, payload)
  return data
}

export const deleteMistake = async (id) => {
  const { data } = await api.delete(`/mistakes/${id}`)
  return data
}

export const getMockQuestions = async (difficulty = 'Mixed', category = 'All', count = 10) => {
  const { data } = await api.get('/mock-questions', {
    params: { difficulty, category, count },
  })
  return data
}

export const getSettings = async () => {
  const { data } = await api.get('/settings')
  return data
}

export const updateSettings = async (settingsData) => {
  const { data } = await api.post('/settings', settingsData)
  return data
}

export const testGeminiConnection = async (apiKey) => {
  const { data } = await api.post('/test-ai', { api_key: apiKey })
  return data
}

export const getReminderStatus = async () => {
  const { data } = await api.get('/reminder-status')
  return data
}

export const triggerTestAlarm = async () => {
  const { data } = await api.post('/test-alarm')
  return data
}

export const exportProgressData = async () => {
  const { data } = await api.get('/export-progress')
  return data
}

export const resetUserProgress = async (mode = 'streak') => {
  const { data } = await api.post('/reset-progress', { mode })
  return data
}

export default api
