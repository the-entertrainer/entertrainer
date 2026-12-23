import { defineStore } from 'pinia'

export const useContentStore = defineStore('content', {
  state: () => ({
    name: 'Naveen Jose',
    brand: 'Entertrainer',
    email: 'mail@entertrainer.in',
    socialLinks: [
      { platform: 'linkedin', label: 'LinkedIn', url: 'https://linkedin.com/in/entertrainer' },
      { platform: 'email', label: 'Email', url: 'mailto:mail@entertrainer.in' }
    ]
  })
})
