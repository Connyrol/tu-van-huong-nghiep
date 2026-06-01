<template>
  <div class="min-h-[80vh] flex items-center justify-center bg-gray-50 py-12 px-4 sm:px-6 lg:px-8">
    <div class="max-w-md w-full space-y-8 bg-white p-10 rounded-2xl shadow-lg border border-gray-100">
      <div>
        <h2 class="mt-2 text-center text-3xl font-extrabold text-gray-900">Tạo tài khoản mới</h2>
      </div>
      
      <form class="mt-8 space-y-6" @submit.prevent="handleRegister">
        <div class="space-y-4">
          <div>
            <label class="block text-sm font-medium text-gray-700 mb-1">Họ và Tên</label>
            <input v-model="form.full_name" type="text" required class="appearance-none rounded-lg block w-full px-3 py-3 border border-gray-300 text-gray-900 focus:outline-none focus:ring-blue-500 focus:border-blue-500 sm:text-sm" placeholder="VD: Lê Minh Hiếu" />
          </div>
          <div>
            <label class="block text-sm font-medium text-gray-700 mb-1">Email</label>
            <input v-model="form.email" type="email" required class="appearance-none rounded-lg block w-full px-3 py-3 border border-gray-300 text-gray-900 focus:outline-none focus:ring-blue-500 focus:border-blue-500 sm:text-sm" placeholder="VD: email@example.com" />
          </div>
          <div>
            <label class="block text-sm font-medium text-gray-700 mb-1">Mật khẩu</label>
            <input v-model="form.password" type="password" required class="appearance-none rounded-lg block w-full px-3 py-3 border border-gray-300 text-gray-900 focus:outline-none focus:ring-blue-500 focus:border-blue-500 sm:text-sm" placeholder="Tối thiểu 6 ký tự" />
          </div>
          <div>
            <label class="block text-sm font-medium text-gray-700 mb-1">Xác nhận Mật khẩu</label>
            <input v-model="form.confirm_password" type="password" required class="appearance-none rounded-lg block w-full px-3 py-3 border border-gray-300 text-gray-900 focus:outline-none focus:ring-blue-500 focus:border-blue-500 sm:text-sm" placeholder="Nhập lại mật khẩu" />
          </div>
        </div>

        <div>
          <button type="submit" class="w-full flex justify-center py-3 px-4 border border-transparent text-sm font-medium rounded-lg text-white bg-green-600 hover:bg-green-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-green-500 transition-colors shadow-md">
            Đăng ký tài khoản
          </button>
        </div>
      </form>
    </div>
  </div>
</template>

<script setup>
import { reactive } from 'vue'

const form = reactive({
  full_name: '',
  email: '',
  password: '',
  confirm_password: '',
  dob: null,
  gender: null
})

const handleRegister = async () => {
  if(form.password !== form.confirm_password) {
    alert("Mật khẩu xác nhận không khớp!")
    return
  }
  
  try {
    await $fetch('http://127.0.0.1:8000/api/auth/register', {
      method: 'POST',
      body: form
    })
    
    alert('Đăng ký thành công! Hãy đăng nhập nhé.')
    navigateTo('/login')
    
  } catch (error) {
    alert('Lỗi: ' + (error.data?.detail || 'Không thể đăng ký'))
  }
}
</script>
