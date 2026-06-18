<template>
  <div class="max-w-4xl mx-auto py-8 px-4 h-[85vh] flex flex-col">
    <div class="bg-blue-900 text-white p-4 rounded-t-2xl shadow-md flex items-center gap-4 z-10">
      <div class="w-12 h-12 bg-white rounded-full flex items-center justify-center text-2xl shadow-inner">🤖</div>
      <div>
        <h2 class="text-xl font-bold">Cố vấn AI CareerGuide</h2>
        <p class="text-blue-200 text-sm font-medium flex items-center gap-1">
          <span class="w-2 h-2 rounded-full bg-green-400 animate-pulse"></span> Trực tuyến
        </p>
      </div>
    </div>
    
    <div ref="chatContainer" class="flex-1 overflow-y-auto p-6 bg-gray-50 border-x border-gray-200 space-y-6 scroll-smooth">
      
      <div class="flex justify-start">
        <div class="bg-white text-gray-800 border border-gray-200 px-5 py-3 rounded-2xl rounded-tl-sm max-w-[80%] shadow-sm">
          Chào bạn! Mình là Trợ lý AI của CareerGuide. Mình đã đọc được hồ sơ tính cách Holland của bạn. Bạn đang băn khoăn điều gì về định hướng ngành nghề không?
        </div>
      </div>

      <div v-for="(msg, index) in messages" :key="index" :class="msg.role === 'User' ? 'flex justify-end' : 'flex justify-start'">
        <div v-if="msg.role === 'Assistant'" class="w-8 h-8 rounded-full bg-blue-100 flex items-center justify-center mr-2 shrink-0 self-end mb-1">🤖</div>
        
        <div 
          :class="msg.role === 'User' ? 'bg-blue-600 text-white rounded-tr-sm' : 'bg-white text-gray-800 border border-gray-200 rounded-tl-sm'" 
          class="px-5 py-3 rounded-2xl max-w-[85%] shadow-sm whitespace-pre-wrap leading-relaxed text-sm"
        >
          {{ msg.content }}
        </div>
      </div>

      <div v-if="isLoading" class="flex justify-start">
        <div class="w-8 h-8 rounded-full bg-blue-100 flex items-center justify-center mr-2 shrink-0 self-end mb-1">🤖</div>
        <div class="bg-white border border-gray-200 px-5 py-4 rounded-2xl rounded-tl-sm shadow-sm flex gap-1 items-center">
          <span class="w-2 h-2 bg-gray-400 rounded-full animate-bounce"></span>
          <span class="w-2 h-2 bg-gray-400 rounded-full animate-bounce" style="animation-delay: 0.2s"></span>
          <span class="w-2 h-2 bg-gray-400 rounded-full animate-bounce" style="animation-delay: 0.4s"></span>
        </div>
      </div>
    </div>

    <form @submit.prevent="sendMessage" class="bg-white p-4 rounded-b-2xl border border-t-0 border-gray-200 shadow-md flex gap-3 items-center">
      <input 
        v-model="newMessage" 
        type="text" 
        placeholder="Nhập câu hỏi của bạn..." 
        class="flex-1 bg-gray-100 rounded-xl px-5 py-3.5 focus:outline-none focus:ring-2 focus:ring-blue-500 transition-shadow text-gray-700" 
        required 
        :disabled="isLoading"
      />
      <button 
        type="submit" 
        :disabled="isLoading"
        class="bg-blue-600 text-white p-3.5 rounded-xl font-bold hover:bg-blue-700 transition-colors disabled:bg-gray-400 flex items-center justify-center shrink-0"
      >
        <svg xmlns="http://www.w3.org/2000/svg" class="h-6 w-6 transform rotate-90" viewBox="0 0 20 20" fill="currentColor"><path d="M10.894 2.553a1 1 0 00-1.788 0l-7 14a1 1 0 001.169 1.409l5-1.429A1 1 0 009 15.571V11a1 1 0 112 0v4.571a1 1 0 00.725.962l5 1.428a1 1 0 001.17-1.408l-7-14z" /></svg>
      </button>
    </form>
  </div>
</template>

<script setup>
import { ref, onMounted, nextTick } from 'vue'

const messages = ref([])
const newMessage = ref('')
const isLoading = ref(false)
const chatContainer = ref(null)

// Cuộn xuống cuối
const scrollToBottom = async () => {
  await nextTick()
  if (chatContainer.value) {
    chatContainer.value.scrollTop = chatContainer.value.scrollHeight
  }
}

// 1. Lấy lịch sử chat khi vào trang
onMounted(async () => {
  const token = localStorage.getItem('access_token')
  if (!token) return navigateTo('/login')

  try {
    const history = await $fetch('http://127.0.0.1:8000/api/ai/history', {
      headers: { 'Authorization': `Bearer ${token}` }
    })
    messages.value = history
    scrollToBottom()
  } catch (error) {
    console.error("Lỗi lấy lịch sử chat:", error)
  }
})

// 2. Gửi tin nhắn
const sendMessage = async () => {
  if (!newMessage.value.trim() || isLoading.value) return

  const token = localStorage.getItem('access_token')
  const userMsg = newMessage.value
  
  messages.value.push({ role: 'User', content: userMsg })
  newMessage.value = ''
  isLoading.value = true
  scrollToBottom()

  try {
    const res = await $fetch('http://127.0.0.1:8000/api/ai/chat', {
      method: 'POST',
      headers: { 'Authorization': `Bearer ${token}` },
      body: { message: userMsg }
    })
    
    messages.value.push({ role: 'Assistant', content: res.reply })
  } catch (e) {
    alert("AI đang bận hoặc lỗi kết nối, thử lại sau nhé!")
    messages.value.push({ role: 'Assistant', content: "Xin lỗi, mình đang gặp chút sự cố kết nối. Bạn thử lại sau nhé!" })
  } finally {
    isLoading.value = false
    scrollToBottom()
  }
}
</script>