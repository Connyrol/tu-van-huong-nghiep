<template>
  <div class="max-w-3xl mx-auto py-12 px-4">
    <div class="bg-white p-8 rounded-2xl shadow-lg border border-gray-100">
      <h1 class="text-3xl font-bold text-blue-900 mb-6">Đăng ký làm Chuyên gia Tư vấn</h1>
      <p class="text-gray-600 mb-8">Hãy chia sẻ thông tin học vấn và kinh nghiệm của bạn để tham gia vào đội ngũ CareerGuide.</p>
      
      <form @submit.prevent="submitApplication" class="space-y-6">
        <div>
          <label class="block text-sm font-medium text-gray-700 mb-2">Trường tốt nghiệp <span class="text-red-500">*</span></label>
          <input v-model="form.school" type="text" required class="w-full px-4 py-3 rounded-lg border border-gray-300 focus:ring-2 focus:ring-blue-500" placeholder="VD: Đại học Quốc gia Hà Nội" />
        </div>
        <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
          <div>
            <label class="block text-sm font-medium text-gray-700 mb-2">Chuyên môn <span class="text-red-500">*</span></label>
            <input v-model="form.specialization" type="text" required class="w-full px-4 py-3 rounded-lg border border-gray-300 focus:ring-2 focus:ring-blue-500" placeholder="VD: Tâm lý học, Marketing..." />
          </div>
          <div>
            <label class="block text-sm font-medium text-gray-700 mb-2">Số năm kinh nghiệm <span class="text-red-500">*</span></label>
            <input v-model="form.experience_years" type="number" min="0" required class="w-full px-4 py-3 rounded-lg border border-gray-300 focus:ring-2 focus:ring-blue-500" placeholder="VD: 5" />
          </div>
        </div>
        <div>
          <label class="block text-sm font-medium text-gray-700 mb-2">Mô tả bản thân <span class="text-red-500">*</span></label>
          <textarea v-model="form.description" rows="5" required class="w-full px-4 py-3 rounded-lg border border-gray-300 focus:ring-2 focus:ring-blue-500" placeholder="Hãy mô tả kinh nghiệm và lý do bạn muốn trở thành cố vấn..."></textarea>
        </div>
        <button type="submit" class="w-full bg-blue-600 text-white font-bold py-4 rounded-xl shadow-md hover:bg-blue-700 transition-all">Gửi Đơn Đăng Ký</button>
      </form>
    </div>
  </div>
</template>

<script setup>
import { reactive } from 'vue'

const form = reactive({ school: '', specialization: '', experience_years: '', description: '' })

const submitApplication = async () => {
  const token = localStorage.getItem('access_token')
  if (!token) { alert('Vui lòng đăng nhập!'); return navigateTo('/login'); }
  
  try {
    await $fetch('http://127.0.0.1:8000/api/consultants/apply', {
      method: 'POST', headers: { 'Authorization': `Bearer ${token}` }, body: form
    })
    alert('Nộp đơn thành công! Hãy theo dõi Hòm thư để nhận kết quả.')
    navigateTo('/')
  } catch (error) {
    alert('Lỗi: ' + (error.data?.detail || 'Hệ thống bận'))
  }
}
</script>