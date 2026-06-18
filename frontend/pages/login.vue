<template>
  <div class="min-h-[80vh] flex items-center justify-center bg-gray-50 py-12 px-4 sm:px-6 lg:px-8">
    <div class="max-w-md w-full space-y-8 bg-white p-10 rounded-2xl shadow-lg border border-gray-100">
      <div>
        <h2 class="mt-2 text-center text-3xl font-extrabold text-gray-900">Chào mừng trở lại</h2>
        <p class="mt-2 text-center text-sm text-gray-600">
          Đăng nhập để tiếp tục hành trình hướng nghiệp
        </p>
      </div>
      
      <form class="mt-8 space-y-6" @submit.prevent="handleLogin">
        <div class="rounded-md shadow-sm -space-y-px">
          <div class="mb-4">
            <label for="email-address" class="block text-sm font-medium text-gray-700 mb-1">Email</label>
            <input id="email-address" v-model="email" type="email" required class="appearance-none rounded-lg relative block w-full px-3 py-3 border border-gray-300 placeholder-gray-500 text-gray-900 focus:outline-none focus:ring-blue-500 focus:border-blue-500 sm:text-sm" placeholder="Nhập địa chỉ email" />
          </div>
          <div>
            <label for="password" class="block text-sm font-medium text-gray-700 mb-1">Mật khẩu</label>
            <input id="password" v-model="password" type="password" required class="appearance-none rounded-lg relative block w-full px-3 py-3 border border-gray-300 placeholder-gray-500 text-gray-900 focus:outline-none focus:ring-blue-500 focus:border-blue-500 sm:text-sm" placeholder="Nhập mật khẩu" />
          </div>
        </div>

        <div>
          <button type="submit" class="group relative w-full flex justify-center py-3 px-4 border border-transparent text-sm font-medium rounded-lg text-white bg-blue-600 hover:bg-blue-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-blue-500 transition-colors shadow-md">
            Đăng nhập ngay
          </button>
        </div>
      </form>
      
      <div class="text-center mt-4">
        <p class="text-sm text-gray-600">
          Chưa có tài khoản? 
          <NuxtLink to="/register" class="font-medium text-blue-600 hover:text-blue-500">Đăng ký tại đây</NuxtLink>
        </p>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'

const email = ref('')
const password = ref('')

const handleLogin = async () => {
  try {
    // Gọi API sang FastAPI Backend
    const response = await $fetch('http://127.0.0.1:8000/api/auth/login', {
      method: 'POST',
      body: {
        email: email.value,
        password: password.value
      }
    })
    
    // Lưu Token vào LocalStorage 
    localStorage.setItem('access_token', response.access_token)
    localStorage.setItem('user_info', JSON.stringify(response.user))
    
    // PHÂN LUỒNG ĐIỀU HƯỚNG TẠI ĐÂY:
    if (response.user.role === 'Admin') {
      alert('Đăng nhập Quản trị viên thành công!')
      // Force reload để load layout Admin (ẩn Navbar user)
      window.location.href = '/admin'
    } else {
      alert('Đăng nhập thành công! Xin chào ' + response.user.full_name)
      // Force reload để hiện Avatar trên Navbar User
      window.location.href = '/'
    }
    
  } catch (error) {
    alert('Đăng nhập thất bại: ' + (error.data?.detail || 'Sai thông tin'))
  }
}
</script>