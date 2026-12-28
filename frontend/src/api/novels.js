import { get, getAllPages } from './client'

export function fetchNovels(options = {}) {
  return getAllPages('/api/v1/novel/', options)
}

export function fetchNovelById(id) {
  return get(`/api/v1/novel/${id}`)
}
