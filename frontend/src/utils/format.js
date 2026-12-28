const LANGUAGE_TO_COUNTRY = {
  Китайский: 'Китай',
  Корейский: 'Корея',
  Японский: 'Япония',
  Английский: 'Англия',
  Испанский: 'Испания',
  Русский: 'Россия',
  English: 'Англия',
  Russian: 'Россия',
  Japanese: 'Япония',
  Korean: 'Корея',
  Chinese: 'Китай',
  Spanish: 'Испания',
  French: 'Франция',
  German: 'Германия',
}

export const countryLabel = (novel) => {
  if (!novel) return ''
  const rawCountry = typeof novel.country === 'string' ? novel.country : novel.country?.name || ''
  if (rawCountry) return LANGUAGE_TO_COUNTRY[rawCountry] || rawCountry
  return (
    LANGUAGE_TO_COUNTRY[novel.originalLanguage] ||
    novel.originalLanguage ||
    novel.genre ||
    novel.genres?.[0] ||
    ''
  )
}

export const formatCount = (value) => new Intl.NumberFormat('ru-RU').format(value ?? 0)

export const pluralize = (value, forms) => {
  const mod10 = value % 10
  const mod100 = value % 100
  if (mod10 === 1 && mod100 !== 11) return forms[0]
  if (mod10 >= 2 && mod10 <= 4 && (mod100 < 12 || mod100 > 14)) return forms[1]
  return forms[2]
}
