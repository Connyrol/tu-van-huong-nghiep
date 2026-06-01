<template>
  <div class="max-w-4xl mx-auto py-16 px-4 sm:px-6 lg:px-8">
    
    <!-- Tiêu đề -->
    <h1 class="text-3xl text-center text-[#1e3a8a] mb-10 tracking-wide">
      Danh sách trường Đại học chia theo khu vực
    </h1>

    <!-- Bộ lọc khu vực -->
    <div class="flex justify-center mb-12">
      <div class="relative w-full max-w-md">
        <select
          v-model="selectedRegion"
          class="w-full appearance-none bg-white border border-gray-300 text-gray-700 py-3 px-6 rounded-full focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-blue-500 transition-shadow cursor-pointer"
        >
          <option value="">Lựa chọn khu vực (Tất cả)</option>
          <option value="Miền Bắc">Miền Bắc</option>
          <option value="Miền Trung">Miền Trung</option>
          <option value="Miền Nam">Miền Nam</option>
        </select>
        <!-- Icon thả xuống tùy chỉnh -->
        <div class="pointer-events-none absolute inset-y-0 right-0 flex items-center px-5 text-gray-500">
          <svg class="fill-current h-4 w-4" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 20 20">
            <path d="M9.293 12.95l.707.707L15.657 8l-1.414-1.414L10 10.828 5.757 6.586 4.343 8z" />
          </svg>
        </div>
      </div>
    </div>

    <!-- Danh sách trường học -->
    <div class="border-t border-gray-300">
      <a
        v-for="(school, index) in filteredSchools"
        :key="index"
        :href="school.url"
        target="_blank"
        rel="noopener noreferrer"
        class="block border-b border-gray-300 py-4 px-2 text-gray-600 hover:text-blue-600 hover:bg-gray-50 transition-colors uppercase text-sm sm:text-base tracking-wide"
      >
        {{ school.name }}
      </a>
    </div>
    
    <!-- Hiển thị khi không có dữ liệu cho khu vực đã chọn -->
    <div v-if="filteredSchools.length === 0" class="text-center py-8 text-gray-500 italic">
      Không có trường đại học nào trong khu vực này.
    </div>

  </div>
</template>

<script setup>
import { ref, computed } from 'vue'

// Biến lưu trữ khu vực đang được chọn
const selectedRegion = ref('')

// Dữ liệu danh sách trường học (Gắn thêm khu vực để bộ lọc hoạt động)
const schools = [
  { 
    name: 'TRƯỜNG ĐẠI HỌC QUẢN LÝ VÀ CÔNG NGHỆ TP.HCM', 
    url: 'https://www.umt.edu.vn/',
    region: 'Miền Nam'
  },
  { 
    name: 'TRƯỜNG ĐẠI HỌC CÔNG NGHỆ THÔNG TIN VÀ TRUYỀN THÔNG - ĐH THÁI NGUYÊN', 
    url: 'https://ictu.edu.vn/', 
    region: 'Miền Bắc'
  },
  { 
    name: 'HỌC VIỆN LỤC QUÂN', 
    url: 'https://hvlq.vn/',
    region: 'Miền Trung'
  },
  { 
    name: 'HỌC VIỆN HÀNG KHÔNG VIỆT NAM', 
    url: 'https://vaa.edu.vn/',
    region: 'Miền Nam'
  },
  { 
    name: 'TRƯỜNG ĐẠI HỌC BÁCH KHOA HÀ NỘI', 
    url: 'https://hust.edu.vn/',
    region: 'Miền Bắc'
  },
  { 
    name: 'TRƯỜNG ĐẠI HỌC KỸ THUẬT CÔNG NGHIỆP - ĐH THÁI NGUYÊN', 
    url: 'https://tnut.edu.vn/',
    region: 'Miền Bắc'
  }
]

// Hàm tính toán danh sách hiển thị dựa trên bộ lọc
const filteredSchools = computed(() => {
  if (!selectedRegion.value) {
    return schools // Nếu không chọn khu vực, hiển thị tất cả
  }
  return schools.filter(school => school.region === selectedRegion.value)
})
</script>