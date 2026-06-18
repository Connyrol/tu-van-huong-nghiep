<template>
  <div class="max-w-7xl mx-auto py-8 px-4 h-[85vh] flex flex-col">
    <h1 class="text-3xl font-extrabold text-blue-900 mb-6">Hòm Thư Nội Bộ</h1>

    <div class="flex-1 bg-white rounded-2xl shadow-lg border border-gray-200 overflow-hidden flex flex-col md:flex-row">
      
      <div class="w-full md:w-1/3 border-r border-gray-200 flex flex-col bg-gray-50/50">
        <div class="p-4 border-b border-gray-200 bg-white">
          <h2 class="font-bold text-gray-700 flex items-center gap-2">
            <span>📥 Hộp thư đến</span>
            <span v-if="unreadCount > 0" class="bg-red-500 text-white text-xs px-2 py-0.5 rounded-full">{{ unreadCount }} mới</span>
          </h2>
        </div>
        
        <div class="flex-1 overflow-y-auto">
          <div v-if="messages.length === 0" class="p-8 text-center text-gray-400 text-sm">
            Chưa có tin nhắn nào.
          </div>
          
          <div 
            v-for="msg in messages" :key="msg.id"
            @click="selectMessage(msg)"
            :class="[
              'p-4 border-b border-gray-100 cursor-pointer transition-colors relative flex flex-col gap-1',
              selectedMessage?.id === msg.id ? 'bg-blue-50 border-l-4 border-l-blue-600' : 'hover:bg-gray-100 border-l-4 border-l-transparent',
              !msg.is_read ? 'bg-white' : 'bg-gray-50'
            ]"
          >
            <div v-if="!msg.is_read" class="absolute top-4 right-4 w-2.5 h-2.5 bg-red-500 rounded-full"></div>
            
            <div class="flex justify-between items-baseline pr-6">
              <span class="text-sm font-bold text-gray-900">{{ msg.sender_name }}</span>
              <span class="text-xs text-gray-400 shrink-0">{{ formatDate(msg.created_at) }}</span>
            </div>

            <div :class="!msg.is_read ? 'font-bold text-blue-900' : 'font-semibold text-gray-700'" class="text-sm truncate">
              {{ msg.subject || '(Không có tiêu đề)' }}
            </div>
            
            <p class="text-xs text-gray-500 truncate mt-0.5">
              {{ msg.content }}
            </p>

            <div class="mt-1">
              <span class="text-[10px] px-2 py-0.5 rounded bg-blue-100 text-blue-700 font-bold uppercase tracking-wider">
                {{ msg.sender_role }}
              </span>
            </div>
          </div>
        </div>
      </div>

      <div class="w-full md:w-2/3 flex flex-col bg-white">
        <template v-if="selectedMessage">
          <div class="p-6 border-b border-gray-100 bg-gray-50/30">
            <div class="flex items-center gap-4 mb-4">
              <div class="w-12 h-12 rounded-full bg-blue-600 text-white flex items-center justify-center text-xl font-bold shadow-sm">
                {{ selectedMessage.sender_name.charAt(0).toUpperCase() }}
              </div>
              <div class="flex-1">
                <h2 class="text-xl font-extrabold text-blue-900 mb-1">{{ selectedMessage.subject || '(Không có tiêu đề)' }}</h2>
                <div class="flex justify-between items-center text-sm">
                  <p class="text-gray-700 font-medium">Người gửi: <span class="font-bold">{{ selectedMessage.sender_name }}</span></p>
                  <p class="text-xs text-gray-400">{{ formatDate(selectedMessage.created_at) }}</p>
                </div>
              </div>
            </div>
          </div>
          
          <div class="p-6 flex-1 overflow-y-auto">
            <div class="text-gray-800 leading-relaxed whitespace-pre-line text-base bg-white p-4 rounded-xl border border-gray-100 shadow-inner">
              {{ selectedMessage.content }}
            </div>
          </div>

          <div class="p-6 border-t border-gray-200 bg-gray-50">
            <form @submit.prevent="sendReply">
              <div class="mb-2 flex items-center gap-2 text-sm text-gray-500 font-medium">
                <span>Tiêu đề phản hồi:</span>
                <span class="font-bold text-gray-700">Re: {{ selectedMessage.subject || 'Tin nhắn' }}</span>
              </div>
              <textarea 
                v-model="replyContent" 
                rows="3" 
                class="w-full px-4 py-3 rounded-xl border border-gray-300 focus:ring-2 focus:ring-blue-500 outline-none resize-none mb-3 bg-white" 
                placeholder="Nhập nội dung phản hồi của bạn tại đây..."
                required
              ></textarea>
              <div class="flex justify-end">
                <button type="submit" class="bg-blue-600 text-white font-bold px-6 py-2.5 rounded-lg hover:bg-blue-700 shadow flex items-center gap-2 transition-colors">
                  <span>Gửi phản hồi</span>
                  <svg xmlns="http://www.w3.org/2000/svg" class="h-4 w-4" viewBox="0 0 20 20" fill="currentColor"><path d="M10.894 2.553a1 1 0 00-1.788 0l-7 14a1 1 0 001.169 1.409l5-1.429A1 1 0 009 15.571V11a1 1 0 112 0v4.571a1 1 0 00.725.962l5 1.428a1 1 0 001.17-1.408l-7-14z" /></svg>
                </button>
              </div>
            </form>
          </div>
        </template>

        <div v-else class="flex-1 flex flex-col items-center justify-center text-gray-400">
          <svg xmlns="http://www.w3.org/2000/svg" class="h-24 w-24 mb-4 opacity-50" fill="none" viewBox="0 0 24 24" stroke="currentColor"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="1" d="M3 8l7.89 5.26a2 2 0 002.22 0L21 8M5 19h14a2 2 0 002-2V7a2 2 0 00-2-2H5a2 2 0 00-2 2v10a2 2 0 002 2z" /></svg>
          <p class="text-lg font-medium">Chọn một tin nhắn từ danh sách để xem nội dung</p>
        </div>
      </div>

    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, computed } from 'vue'

const messages = ref([])
const selectedMessage = ref(null)
const replyContent = ref('')

const unreadCount = computed(() => messages.value.filter(m => !m.is_read).length)

const fetchInbox = async () => {
  const token = localStorage.getItem('access_token')
  if (!token) return navigateTo('/login')

  try {
    messages.value = await $fetch('http://127.0.0.1:8000/api/mailbox/inbox', {
      headers: { 'Authorization': `Bearer ${token}` }
    })
  } catch (error) {
    console.error("Lỗi tải hộp thư:", error)
  }
}

onMounted(fetchInbox)

const selectMessage = async (msg) => {
  selectedMessage.value = msg
  replyContent.value = '' 

  if (!msg.is_read) {
    const token = localStorage.getItem('access_token')
    try {
      await $fetch(`http://127.0.0.1:8000/api/mailbox/${msg.id}/read`, {
        method: 'PUT',
        headers: { 'Authorization': `Bearer ${token}` }
      })
      msg.is_read = true
    } catch (error) {
      console.error("Lỗi cập nhật trạng thái đã đọc:", error)
    }
  }
}

const sendReply = async () => {
  if (!selectedMessage.value) return
  
  const token = localStorage.getItem('access_token')
  // Tự động tạo tiêu đề hồi đáp dạng Re: [Tiêu đề cũ]
  const replySubject = `Re: ${selectedMessage.value.subject || 'Tin nhắn'}`

  try {
    await $fetch('http://127.0.0.1:8000/api/mailbox/send', {
      method: 'POST',
      headers: { 'Authorization': `Bearer ${token}` },
      body: {
        receiver_id: selectedMessage.value.sender_id,
        subject: replySubject, // Truyền subject lên backend
        content: replyContent.value
      }
    })
    
    alert('🎉 Gửi phản hồi thành công!')
    replyContent.value = ''
    fetchInbox() // Làm mới hộp thư
  } catch (error) {
    alert('Lỗi gửi tin nhắn: ' + (error.data?.detail || error.message))
  }
}

const formatDate = (dateString) => {
  if (!dateString) return ''
  const options = { year: 'numeric', month: '2-digit', day: '2-digit', hour: '2-digit', minute: '2-digit' }
  return new Date(dateString).toLocaleDateString('vi-VN', options)
}
</script>