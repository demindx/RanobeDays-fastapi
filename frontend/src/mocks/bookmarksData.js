import { userBookmarks } from './profileData'

export const initialBookmarks = userBookmarks.map((bookmark, index) => ({
  id: bookmark.id,
  name: bookmark.name,
  isPublic: bookmark.isPublic,
  order: index + 1,
  items: bookmark.novels.map((novel) => ({
    ...novel,
    id: `bm-${novel.id}`,
    novelId: novel.id,
    href: `/novel/${novel.id}`,
  })),
}))
