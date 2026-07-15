<template>
  <div class="max-w-4xl mx-auto py-16 px-4 sm:px-6 lg:px-8">
    
    <h1 class="text-3xl text-center text-[#1e3a8a] mb-10 tracking-wide font-bold">
      Danh sách Ngành học đào tạo
    </h1>

    <div class="flex justify-center mb-12">
      <div class="relative w-full max-w-md">
        <select
          v-model="selectedGroup"
          class="w-full appearance-none bg-white border border-gray-300 text-gray-700 py-3 px-6 rounded-full focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-blue-500 transition-shadow cursor-pointer"
        >
          <option value="">Lựa chọn ngành học (Tất cả)</option>
          <option value="Kinh tế, Quản lý và Dịch vụ">Kinh tế, Quản lý và Dịch vụ</option>
          <option value="Máy tính và Công nghệ thông tin">Máy tính và Công nghệ thông tin</option>
          <option value="Sức khỏe">Sức khỏe</option>
          <option value="Sư phạm">Sư phạm</option>
          <option value="Văn hóa - Nghệ thuật">Văn hóa - Nghệ thuật</option>
        </select>
        <div class="pointer-events-none absolute inset-y-0 right-0 flex items-center px-5 text-gray-500">
          <svg class="fill-current h-4 w-4" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 20 20">
            <path d="M9.293 12.95l.707.707L15.657 8l-1.414-1.414L10 10.828 5.757 6.586 4.343 8z" />
          </svg>
        </div>
      </div>
    </div>

    <div class="border-t border-gray-300">
      <a
        v-for="(major, index) in filteredMajors"
        :key="index"
        :href="major.url"
        target="_blank"
        rel="noopener noreferrer"
        class="block border-b border-gray-300 py-4 px-2 hover:bg-gray-50 transition-colors"
      >
        <div class="text-xs font-bold text-blue-500 mb-1 tracking-wider uppercase">{{ major.group }}</div>
        <div class="text-gray-700 hover:text-blue-700 font-semibold uppercase text-sm sm:text-base tracking-wide">
          {{ major.name }}
        </div>
      </a>
    </div>
    
    <div v-if="filteredMajors.length === 0" class="text-center py-8 text-gray-500 italic">
      Không có ngành học nào thuộc khối ngành này.
    </div>

  </div>
</template>

<script setup>
import { ref, computed } from 'vue'

const selectedGroup = ref('')

// Dữ liệu danh sách ngành học (Bạn có thể tự thay url các bài báo vào đây)
const majors = [
  { 
    name: 'Quản trị Kinh doanh', 
    url: 'https://careerviet.vn/vi/talentcommunity/wiki-career/quan-tri-kinh-doanh-la-gi-chuong-trinh-dao-tao-co-hoi-nghe-nghiep.35A52512.html?gad_source=1&gad_campaignid=23922406001&gbraid=0AAAAADNFRf-BCWjQo5KfHtxnuH-wRhlJ3&gclid=CjwKCAjwl97RBhBWEiwAa9rbXYGfL4dkCrzOIOAVFLYrPZa4atD3oMj2NAO8x83C9fXjqJbbTq6ajBoCik8QAvD_BwE',
    group: 'Kinh tế, Quản lý và Dịch vụ'
  },
  { 
    name: 'Kỹ thuật Phần mềm', 
    url: 'https://swinburne-vn.edu.vn/nganh-ky-thuat-phan-mem/', 
    group: 'Máy tính và Công nghệ thông tin'
  },
  { 
    name: 'Y đa khoa', 
    url: 'https://tuetinh.edu.vn/y-da-khoa-la-gi/',
    group: 'Sức khỏe'
  },
  { 
    name: 'Sư phạm Toán học', 
    url: 'https://trangedu.com/nganh/su-pham-toan-hoc/#tong-quan',
    group: 'Sư phạm'
  },
  { 
    name: 'Thiết kế Đồ họa', 
    url: 'https://example.com/bai-viet-do-hoa',
    group: 'Văn hóa - Nghệ thuật'
  }
]

const filteredMajors = computed(() => {
  if (!selectedGroup.value) {
    return majors
  }
  return majors.filter(m => m.group === selectedGroup.value)
})
</script>