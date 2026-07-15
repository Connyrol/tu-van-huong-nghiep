<template>
  <div class="bg-gray-50 min-h-screen py-10 px-4 sm:px-6 lg:px-8">
    
    <div class="max-w-4xl mx-auto">
      
      <!-- PHẦN 1: GIAO DIỆN LÀM BÀI TRẮC NGHIỆM -->
      <div v-if="!isFinished">
        
        <!-- Thanh tiến trình (Progress Bar) -->
        <div class="mb-10 sticky top-16 bg-gray-50 pt-4 pb-2 z-10">
          <div class="flex justify-between text-sm font-bold text-gray-500 mb-2 uppercase tracking-wider">
            <span>Tiến độ: {{ Math.round(((currentPage - 1) / totalPages) * 100) }}%</span>
            <span>Trang {{ currentPage }} / {{ totalPages }}</span>
          </div>
          <div class="w-full bg-gray-200 rounded-full h-2.5 shadow-inner">
            <div class="bg-green-600 h-2.5 rounded-full transition-all duration-500" :style="{ width: ((currentPage - 1) / totalPages) * 100 + '%' }"></div>
          </div>
        </div>

        <div class="text-center mb-10">
          <h1 class="text-2xl font-extrabold text-blue-900 mb-2">Chọn mức độ phù hợp của phát biểu với bạn</h1>
          
          <!-- Bảng chú giải Legend (Giữ cố định trên đầu) -->
          <div class="flex justify-center gap-4 sm:gap-10 mt-8">
            <div v-for="opt in likertOptions" :key="'legend-'+opt.value" class="flex flex-col items-center w-16 sm:w-20">
              <div :class="`w-10 h-10 sm:w-12 sm:h-12 rounded-full border-[3px] mb-2 ${opt.baseClass}`"></div>
              <span class="text-xs sm:text-sm font-semibold text-gray-700 text-center whitespace-pre-line leading-tight">{{ opt.label }}</span>
            </div>
          </div>
        </div>
        
        <!-- Vùng hiển thị 10 Câu Hỏi của trang hiện tại -->
        <div class="space-y-6">
          <div v-for="(q, index) in paginatedQuestions" :key="q.id" class="bg-white p-6 sm:p-10 rounded-3xl shadow-sm border border-gray-100 hover:shadow-md transition-shadow">
            <p class="text-lg sm:text-xl font-bold text-gray-800 mb-8 text-center">
              {{ (currentPage - 1) * itemsPerPage + index + 1 }}. {{ q.content }}
            </p>
            
            <!-- 5 Hình tròn lựa chọn -->
            <div class="flex justify-center gap-4 sm:gap-10">
              <label v-for="opt in likertOptions" :key="opt.value" class="relative cursor-pointer group flex items-center justify-center">
                <input type="radio" :name="'q'+q.id" :value="opt.value" v-model="answers[q.id]" class="hidden" />
                
                <div 
                  :class="[
                    'w-10 h-10 sm:w-12 sm:h-12 rounded-full border-[3px] transition-all duration-200 flex items-center justify-center',
                    answers[q.id] === opt.value ? opt.selectedClass : opt.baseClass + ' hover:scale-110'
                  ]"
                >
                  <svg v-if="answers[q.id] === opt.value" xmlns="http://www.w3.org/2000/svg" class="h-6 w-6 text-gray-800" viewBox="0 0 20 20" fill="currentColor">
                    <path fill-rule="evenodd" d="M16.707 5.293a1 1 0 010 1.414l-8 8a1 1 0 01-1.414 0l-4-4a1 1 0 011.414-1.414L8 12.586l7.293-7.293a1 1 0 011.414 0z" clip-rule="evenodd" />
                  </svg>
                </div>
              </label>
            </div>
          </div>
        </div>

        <!-- Điều hướng phân trang -->
        <div class="mt-12 flex flex-col items-center border-t border-gray-200 pt-8">
          <p v-if="!canProceed" class="text-red-500 font-medium text-sm mb-4">Vui lòng hoàn thành tất cả các câu hỏi trên trang này để đi tiếp.</p>
          
          <div class="flex gap-4 w-full justify-center">
            <button 
              v-if="currentPage > 1" 
              @click="prevPage" 
              class="bg-gray-200 text-gray-700 font-bold px-8 py-4 rounded-full hover:bg-gray-300 transition-colors"
            >
              Quay lại
            </button>

            <!-- Nếu chưa đến trang cuối -> Hiện nút Tiếp theo -->
            <button 
              v-if="currentPage < totalPages" 
              @click="nextPage" 
              :disabled="!canProceed"
              :class="!canProceed ? 'bg-gray-300 text-gray-500 cursor-not-allowed' : 'bg-green-600 text-white hover:bg-green-700 shadow-lg hover:-translate-y-1'"
              class="font-bold text-lg px-12 py-4 rounded-full transition-all flex items-center gap-2"
            >
              Tiếp theo
            </button>

            <!-- Nếu là trang cuối -> Hiện nút Nộp bài -->
            <button 
              v-else 
              @click="submitTest" 
              :disabled="!canProceed"
              :class="!canProceed ? 'bg-gray-300 text-gray-500 cursor-not-allowed' : 'bg-blue-600 text-white hover:bg-blue-700 shadow-xl hover:-translate-y-1'"
              class="font-bold text-xl px-16 py-4 rounded-full transition-all"
            >
              Nộp bài
            </button>
          </div>
        </div>

      </div>

      <!-- PHẦN 2: GIAO DIỆN KẾT QUẢ SAU KHI NỘP BÀI -->
      <div v-else class="animate-fade-in-up mt-10">
        <div class="text-center mb-12">
          <div class="inline-block bg-green-100 text-green-800 font-bold px-6 py-2 rounded-full text-sm mb-4">HOÀN THÀNH</div>
          <h1 class="text-4xl font-extrabold text-blue-900 mb-4">Kết quả Trắc nghiệm Holland</h1>
          <p class="text-gray-600 text-lg">Dưới đây là thống kê điểm số và mã tính cách đại diện cho bạn.</p>
        </div>

        <div class="flex flex-col lg:flex-row gap-10 items-start">
          <!-- Cột Trái: Bảng thống kê điểm số -->
          <div class="lg:w-1/3 w-full bg-white p-8 rounded-3xl shadow-sm border border-gray-100 sticky top-24">
            <h3 class="text-xl font-bold text-gray-900 mb-6 border-b pb-4">Thống kê điểm số</h3>
            <div class="space-y-6">
              <div v-for="(score, type) in resultScores" :key="type">
                <div class="flex justify-between text-sm font-bold mb-2 text-gray-700">
                  <span>{{ type }} - {{ getTypeName(type) }}</span>
                  <span class="bg-gray-100 px-2 py-0.5 rounded">{{ score }} đ</span>
                </div>
                <div class="w-full bg-gray-100 rounded-full h-3">
                  <div class="h-3 rounded-full" :class="getTypeColor(type)" :style="{ width: Math.max((score / 10) * 100, 5) + '%' }"></div>
                </div>
              </div>
            </div>
          </div>

          <!-- Cột Phải: Kết quả & Giải thích -->
          <div class="lg:w-2/3 w-full space-y-8">
            <div class="bg-blue-50 border border-blue-100 p-10 rounded-3xl text-center shadow-sm">
              <p class="text-blue-600 font-bold mb-3 uppercase tracking-widest text-sm">Mã Holland đại diện của bạn</p>
              <div class="text-7xl font-black text-blue-900 tracking-widest drop-shadow-sm mb-2">
                {{ finalCode }}
              </div>
            </div>

            <h3 class="text-2xl font-extrabold text-gray-900 pt-4">Phân tích chuyên sâu:</h3>
            
            <div v-for="letter in finalCode.split('')" :key="letter" class="bg-white p-8 rounded-3xl shadow-sm border border-gray-100 flex gap-6 hover:shadow-md transition-shadow">
              <div class="w-20 h-20 shrink-0 rounded-2xl flex items-center justify-center text-4xl font-black text-white shadow-inner transform rotate-3" :class="getTypeColor(letter)">
                {{ letter }}
              </div>
              <div>
                <h4 class="text-2xl font-bold text-gray-900 mb-3">{{ getTypeName(letter) }}</h4>
                <p class="text-gray-600 leading-relaxed text-lg">{{ getTypeDesc(letter) }}</p>
              </div>
            </div>

            <div class="mt-12 bg-white p-10 rounded-3xl border border-gray-200 text-center shadow-sm">
              <h3 class="text-xl font-bold mb-6">Bạn muốn hiểu rõ hơn về lộ trình của mình?</h3>
              <div class="flex flex-col sm:flex-row justify-center gap-4">
                <NuxtLink to="/appointments/book" class="bg-blue-900 text-white font-bold px-8 py-4 rounded-full hover:bg-blue-800 shadow-md transition-all hover:-translate-y-1">
                  Đặt lịch chuyên gia 1:1
                </NuxtLink>
                <NuxtLink to="/chat" class="bg-white text-blue-900 font-bold border-2 border-blue-900 px-8 py-4 rounded-full hover:bg-blue-50 shadow-sm transition-all hover:-translate-y-1">
                  Hỏi Trợ lý AI ngay
                </NuxtLink>
              </div>
            </div>
          </div>
        </div>
      </div>

    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'

const questions = ref([])
const answers = ref({})

const isFinished = ref(false)
const resultScores = ref({})
const finalCode = ref('')

// --- LOGIC PHÂN TRANG ---
const currentPage = ref(1)
const itemsPerPage = 10

const totalPages = computed(() => Math.ceil(questions.value.length / itemsPerPage))

const paginatedQuestions = computed(() => {
  const start = (currentPage.value - 1) * itemsPerPage
  const end = start + itemsPerPage
  return questions.value.slice(start, end)
})

// Kiểm tra xem trang hiện tại đã tick đủ đáp án chưa
const canProceed = computed(() => {
  if (paginatedQuestions.value.length === 0) return false
  return paginatedQuestions.value.every(q => answers.value[q.id] !== undefined)
})

const nextPage = () => {
  if (canProceed.value && currentPage.value < totalPages.value) {
    currentPage.value++
    window.scrollTo({ top: 0, behavior: 'smooth' })
  }
}

const prevPage = () => {
  if (currentPage.value > 1) {
    currentPage.value--
    window.scrollTo({ top: 0, behavior: 'smooth' })
  }
}

// Cấu hình UI Likert
const likertOptions = [
  { value: -2, label: 'Rất không\nđồng ý', baseClass: 'border-red-300 bg-white', selectedClass: 'bg-red-400 border-red-400' },
  { value: -1, label: 'Không\nđồng ý', baseClass: 'border-orange-300 bg-white', selectedClass: 'bg-orange-300 border-orange-300' },
  { value: 0, label: 'Trung lập', baseClass: 'border-gray-300 bg-white', selectedClass: 'bg-gray-300 border-gray-300' },
  { value: 1, label: 'Đồng ý', baseClass: 'border-green-400 bg-white', selectedClass: 'bg-green-400 border-green-400' },
  { value: 2, label: 'Rất\nđồng ý', baseClass: 'border-teal-400 bg-white', selectedClass: 'bg-teal-500 border-teal-500' }
]

const hollandDict = {
  'R': { name: 'Kỹ thuật (Realistic)', color: 'bg-red-500', desc: 'Thích làm việc với máy móc, công cụ, thực tế và hành động. Phù hợp với các ngành: Kỹ sư, Cơ khí, Nông nghiệp, Xây dựng...' },
  'I': { name: 'Nghiên cứu (Investigative)', color: 'bg-orange-500', desc: 'Thích phân tích, quan sát và giải quyết vấn đề bằng tư duy logic. Phù hợp với các ngành: Phân tích dữ liệu, Bác sĩ, Lập trình viên, Nghiên cứu khoa học...' },
  'A': { name: 'Nghệ thuật (Artistic)', color: 'bg-yellow-500', desc: 'Thích sáng tạo, phá vỡ khuôn mẫu và tự do thể hiện bản thân. Phù hợp với các ngành: Thiết kế đồ họa, Kiến trúc, Nhạc sĩ, Content Creator...' },
  'S': { name: 'Xã hội (Social)', color: 'bg-green-500', desc: 'Thích giao tiếp, giúp đỡ, hướng dẫn và chăm sóc người khác. Phù hợp với các ngành: Giáo viên, Tâm lý học, Nhân sự, Y tá...' },
  'E': { name: 'Quản lý (Enterprising)', color: 'bg-blue-500', desc: 'Thích lãnh đạo, thuyết phục, kinh doanh và hướng tới mục tiêu lợi nhuận. Phù hợp với các ngành: Quản trị kinh doanh, Marketing, Luật sư, Sales...' },
  'C': { name: 'Nghiệp vụ (Conventional)', color: 'bg-purple-500', desc: 'Thích làm việc với con số, giấy tờ, có tổ chức và cẩn thận tỉ mỉ. Phù hợp với các ngành: Kế toán, Kiểm toán, Hành chính văn phòng, Logistic...' }
}

const getTypeName = (code) => hollandDict[code]?.name || code
const getTypeColor = (code) => hollandDict[code]?.color || 'bg-gray-500'
const getTypeDesc = (code) => hollandDict[code]?.desc || ''

onMounted(async () => {
  try {
    const data = await $fetch('http://127.0.0.1:8000/api/holland/questions')
    questions.value = data
  } catch (e) {
    alert("Lỗi tải câu hỏi từ Backend!")
  }
})

const submitTest = async () => {
  if (!canProceed.value) return

  const token = localStorage.getItem('access_token')
  if (!token) {
    alert("Bạn cần đăng nhập để lưu kết quả!")
    navigateTo('/login')
    return
  }

  const formattedAnswers = Object.keys(answers.value).map(id => ({
    question_id: parseInt(id),
    score: answers.value[id]
  }))

  try {
    const res = await $fetch('http://127.0.0.1:8000/api/holland/submit', {
      method: 'POST',
      headers: { 'Authorization': `Bearer ${token}` },
      body: { answers: formattedAnswers }
    })
    
    resultScores.value = res.scores
    finalCode.value = res.holland_code
    isFinished.value = true
    window.scrollTo({ top: 0, behavior: 'smooth' })

    const storedUser = JSON.parse(localStorage.getItem('user_info') || '{}')
    storedUser.current_holland_code = res.holland_code
    localStorage.setItem('user_info', JSON.stringify(storedUser))

  } catch (e) {
    alert("Lỗi khi nộp bài: " + (e.data?.detail || e.message))
  }
}
</script>

<style scoped>
.animate-fade-in-up {
  animation: fadeInUp 0.6s ease-out forwards;
}
@keyframes fadeInUp {
  from { opacity: 0; transform: translateY(20px); }
  to { opacity: 1; transform: translateY(0); }
}
</style>