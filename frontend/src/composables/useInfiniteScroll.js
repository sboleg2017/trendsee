import { ref, onMounted, onUnmounted } from 'vue'

/**
 * Composable для бесконечного скролла.
 *
 * @param {Function} loadMore — функция загрузки следующей порции данных.
 * @param {number} threshold — расстояние до конца страницы в px (по ТЗ: 500).
 */
export function useInfiniteScroll(loadMore, threshold = 500) {
  const isLoading = ref(false)
  const hasMore = ref(true)

  async function handleScroll() {
    if (isLoading.value || !hasMore.value) return

    const scrollBottom =
      document.documentElement.scrollHeight -
      window.scrollY -
      window.innerHeight

    if (scrollBottom < threshold) {
      isLoading.value = true
      try {
        const more = await loadMore()
        hasMore.value = more
      } catch (err) {
        console.error('Infinite scroll error:', err)
      } finally {
        isLoading.value = false
      }
    }
  }

  onMounted(() => {
    window.addEventListener('scroll', handleScroll, { passive: true })
  })

  onUnmounted(() => {
    window.removeEventListener('scroll', handleScroll)
  })

  return { isLoading, hasMore }
}
