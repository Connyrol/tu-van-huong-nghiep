<template>
  <div class="max-w-2xl mx-auto py-8 px-4 h-[80vh] flex flex-col">
    <h2 class="text-2xl font-bold text-center mb-6 text-blue-900">Trợ lý AI Tư vấn Hướng nghiệp</h2>
    
    <!-- Khung tin nhắn -->
    <div class="flex-1 overflow-y-auto p-4 bg-white rounded-xl shadow-inner border border-gray-200 mb-4 space-y-4">
      <div v-for="(msg, index) in messages" :key="index" :class="msg.role === 'User' ? 'text-right' : 'text-left'">
        <span :class="msg.role === 'User' ? 'bg-blue-600 text-white' : 'bg-gray-200 text-gray-800'" class="inline-block px-4 py-2 rounded-lg max-w-[80%]">
          {{ msg.content }}
        </span>
      </div>
    </div>

    <!-- Ô nhập liệu -->
    <form @submit.prevent="sendMessage" class="flex gap-2">
      <input v-model="newMessage" type="text" placeholder="Hỏi AI về nghề nghiệp..." class="flex-1 border rounded-lg px-4 py-3 focus:outline-none focus:ring-2 focus:ring-blue-500" required />
      <button type="submit" class="bg-blue-600 text-white px-6 py-3 rounded-lg font-bold hover:bg-blue-700">Gửi</button>
    </form>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'

const messages = ref([])
const newMessage = ref('')

// 1. Lấy lịch sử chat khi vào trang
onMounted(async () => {
  const token = localStorage.getItem('access_token')
  const history = await $fetch('http://127.0.0.1:8000/api/ai/history', {
    headers: { 'Authorization': `Bearer ${token}` }
  })
  messages.value = history
})

// 2. Gửi tin nhắn
const sendMessage = async () => {
  const token = localStorage.getItem('access_token')
  const userMsg = newMessage.value
  
  // Thêm tin nhắn user vào giao diện
  messages.value.push({ role: 'User', content: userMsg })
  newMessage.value = ''

  try {
    const res = await $fetch('http://127.0.0.1:8000/api/ai/chat', {
      method: 'POST',
      headers: { 'Authorization': `Bearer ${token}` },
      body: { message: userMsg }
    })
    // Thêm tin nhắn AI vào giao diện
    messages.value.push({ role: 'Assistant', content: res.reply })
  } catch (e) {
    alert("AI đang bận, thử lại sau nhé!")
  }
}
</script>