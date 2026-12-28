export const profileUser = {
  id: '2048',
  joinDate: '2024-09-15',
  stats: {
    chaptersRead: 1847,
    novelsCompleted: 12,
    readingHours: 347,
    streakDays: 23,
    bestDay: 14,
    bestDayDate: '2026-07-12',
    activeDays: 47,
    calendarTotal: 1623,
    bookmarksCount: 5,
    commentsCount: 34,
  },
  teams: [
    { id: 'team-1', name: 'Клан Феникса', memberCount: 12 },
    { id: 'team-2', name: 'Переводчик', memberCount: 8 },
    { id: 'team-3', name: 'Ночные чтецы', memberCount: 24 },
    { id: 'team-4', name: 'Библиотека', memberCount: 16 },
  ],
}

function generateCalendarData() {
  const data = []
  const now = new Date()
  const values = []
  let seed = 20260712
  const random = () => {
    seed = (seed * 1664525 + 1013904223) % 4294967296
    return seed / 4294967296
  }
  for (let i = 119; i >= 0; i--) {
    const date = new Date(now)
    date.setDate(date.getDate() - i)
    const dateStr = date.toISOString().slice(0, 10)
    const dayOfWeek = date.getDay()
    const wave = 4.5 + Math.sin(i * 0.31) * 2.2 + Math.cos(i * 0.13) * 1.8
    const weekend = dayOfWeek === 0 || dayOfWeek === 6 ? 0.6 : 1
    const zero = random() < 0.12 && i > 6
    const raw = zero ? 0 : Math.max(0, Math.round(wave * weekend * (0.45 + random() * 1.4)))
    values.push({ date: dateStr, count: raw })
  }
  const currentTotal = values.reduce((sum, day) => sum + day.count, 0)
  const target = 1623
  const scale = target / currentTotal
  let total = 0
  values.forEach((day) => {
    day.count = day.count ? Math.max(1, Math.round(day.count * scale)) : 0
    total += day.count
  })
  const activeIndexes = values
    .map((day, index) => (day.count ? index : -1))
    .filter((index) => index >= 0)
  let cursor = activeIndexes.length - 1
  while (total !== target && cursor >= 0) {
    const index = activeIndexes[Math.abs(cursor) % activeIndexes.length]
    values[index].count += total < target ? 1 : -1
    total += total < target ? 1 : -1
    cursor -= 1
    if (cursor < -activeIndexes.length * 2) break
  }
  data.push(...values)
  return data
}

export const calendarData = generateCalendarData()

export const userBookmarks = [
  {
    id: 'b-1',
    name: 'Читаю',
    novelCount: 4,
    isPublic: true,
    novels: [
      {
        id: 1,
        title: 'Легенда пепельного трона',
        author: 'Куанг Ли',
        coverStyle: 'from-lime-300 to-emerald-500',
        chapterLabel: 'Глава 129',
        rating: 4.8,
      },
      {
        id: 4,
        title: 'Путь ледяного феникса',
        author: 'Мин Сон',
        coverStyle: 'from-indigo-300 to-violet-600',
        chapterLabel: 'Глава 215',
        rating: 4.9,
      },
      {
        id: 9,
        title: 'Я Сам Решаю Судьбу',
        author: 'Ло Вэй',
        coverStyle: 'from-lime-300 to-green-500',
        coverUrl: 'https://tl.rulate.ru/i/book/26/3/29296-100100.jpg',
        chapterLabel: 'Глава 21',
        rating: 4.7,
      },
      {
        id: 6,
        title: 'Песнь лунного клинка',
        author: 'Ло Юн',
        coverStyle: 'from-sky-300 to-indigo-500',
        chapterLabel: 'Глава 92',
        rating: 4.7,
      },
    ],
  },
  {
    id: 'b-2',
    name: 'В планах',
    novelCount: 8,
    isPublic: false,
    novels: [
      {
        id: 3,
        title: 'Алхимик без имени',
        author: 'Андрес Рой',
        coverStyle: 'from-amber-300 to-orange-500',
        chapterLabel: 'Глава 410',
        rating: 4.6,
      },
      {
        id: 5,
        title: 'Тень архивариуса',
        author: 'Рин Араи',
        coverStyle: 'from-rose-300 to-pink-600',
        chapterLabel: 'Глава 34',
        rating: 4.5,
      },
      {
        id: 7,
        title: 'Наследник бездны',
        author: 'Сара Морн',
        coverStyle: 'from-fuchsia-400 to-purple-700',
        chapterLabel: 'Глава 56',
        rating: 4.4,
      },
    ],
  },
  {
    id: 'b-3',
    name: 'Прочитано',
    novelCount: 12,
    isPublic: true,
    novels: [
      {
        id: 10,
        title: 'Император Пути Пилюль и Боевых Искусств',
        author: 'Цинь Жун',
        coverStyle: 'from-amber-300 to-orange-600',
        coverUrl: 'https://tl.rulate.ru/i/book/26/4/22438-100100.jpg',
        chapterLabel: 'Завершено',
        rating: 4.6,
      },
      {
        id: 11,
        title: 'Грибной господин',
        author: 'Мо Цзюнь',
        coverStyle: 'from-green-300 to-emerald-600',
        coverUrl: 'https://tl.rulate.ru/i/book/26/4/24333-100100.jpg',
        chapterLabel: 'Завершено',
        rating: 4.5,
      },
    ],
  },
]

export const userComments = [
  {
    id: 'c-1',
    novelId: 1,
    novelTitle: 'Легенда пепельного трона',
    text: 'Одна из лучших новелл в жанре политического фэнтези. Персонажи прописаны глубоко, интриги держат в напряжении до последней главы.',
    date: '2026-06-10',
    likes: 12,
  },
  {
    id: 'c-2',
    novelId: 4,
    novelTitle: 'Путь ледяного феникса',
    text: 'Сильная героиня, отличная динамика боёв. Немного затянута арка кланов, но в целом очень достойно.',
    date: '2026-06-07',
    likes: 8,
  },
  {
    id: 'c-3',
    novelId: 9,
    novelTitle: 'Я Сам Решаю Судьбу',
    text: 'Концепция с системой выбора сделана интересно. Жду продолжения!',
    date: '2026-06-03',
    likes: 5,
  },
  {
    id: 'c-4',
    novelId: 6,
    novelTitle: 'Песнь лунного клинка',
    text: 'Боевые сцены на высшем уровне. Перевод качественный, читается на одном дыхании.',
    date: '2026-05-28',
    likes: 15,
  },
  {
    id: 'c-5',
    novelId: 12,
    novelTitle: 'Марвел: Начиная со способности копировать таланты сверхлюдей',
    text: 'Неожиданно хороший фанфик по Marvel. Автор явно знает вселенную.',
    date: '2026-05-20',
    likes: 3,
  },
]
