<template>
  <div class="max-w-4xl mx-auto py-16 px-4 sm:px-6 lg:px-8">
    
    <h1 class="text-3xl text-center text-[#1e3a8a] mb-10 tracking-wide font-bold">
      Danh sách Khóa học Kỹ năng
    </h1>

    <div class="flex justify-center mb-12">
      <div class="relative w-full max-w-md">
        <select
          v-model="selectedTarget"
          class="w-full appearance-none bg-white border border-gray-300 text-gray-700 py-3 px-6 rounded-full focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-blue-500 transition-shadow cursor-pointer"
        >
          <option value="">Lựa chọn khóa học (Tất cả)</option>
          <option value="Dành cho học sinh lớp 10-12">Dành cho học sinh lớp 10-12</option>
          <option value="Dành cho sinh viên">Dành cho sinh viên</option>
        </select>
        <div class="pointer-events-none absolute inset-y-0 right-0 flex items-center px-5 text-gray-500">
          <svg class="fill-current h-4 w-4" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 20 20">
            <path d="M9.293 12.95l.707.707L15.657 8l-1.414-1.414L10 10.828 5.757 6.586 4.343 8z" />
          </svg>
        </div>
      </div>
    </div>

    <div class="mt-8 bg-amber-50 border border-amber-200 rounded-2xl p-12 text-center shadow-sm">
      <h3 class="text-xl font-bold text-amber-900 mb-2">Hệ thống đang cập nhật</h3>
      <p class="text-amber-700 font-medium">Các khóa học sẽ được cập nhật trong thời gian sắp tới.</p>
    </div>

  </div>
</template>

<script setup>
import { ref } from 'vue'

const selectedTarget = ref('')
</script>