import { defineStore } from 'pinia'

export const useAuthStore = defineStore('auth', {
  state: () => ({
    form: {
      username: ''
    }
  }),
  actions: {
    updateForm(field, value) {
      this.form[field] = value
    },
    resetForm() {
      this.form = {
        username: ''
      }
    }
  }
})