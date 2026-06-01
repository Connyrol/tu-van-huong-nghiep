<template>
  <div class="max-w-7xl mx-auto py-12 px-4 sm:px-6 lg:px-8">
    
    <div class="text-center mb-16 max-w-3xl mx-auto">
      <div class="inline-block bg-blue-100 text-blue-800 font-bold px-4 py-1.5 rounded-full text-sm mb-4">
        Khám Phá Bản Thân
      </div>
      <h1 class="text-4xl font-extrabold text-gray-900 mb-6">Trắc nghiệm Mật mã Holland (RIASEC)</h1>
      <p class="text-lg text-gray-600 leading-relaxed mb-8">
        Học thuyết Holland được phát triển bởi Tiến sĩ Tâm lý học người Mỹ - John Holland. Ông tin rằng sự nghiệp thành công và sự hài lòng trong công việc phụ thuộc vào sự phù hợp giữa **tính cách cá nhân** và **môi trường làm việc**. 
      </p>
      <NuxtLink to="/holland-test/start" class="inline-block bg-blue-600 text-white font-bold text-lg px-10 py-4 rounded-full shadow-lg hover:bg-blue-700 hover:shadow-xl transition-all transform hover:-translate-y-1">
        Bắt đầu làm bài ngay
      </NuxtLink>
    </div>

    <div class="mb-12 text-center">
      <h2 class="text-2xl font-bold text-gray-900 mb-2">6 Nhóm Tính Cách Holland</h2>
      <p class="text-gray-500">Mỗi chúng ta đều mang trong mình sự kết hợp của 6 nhóm tính cách này với các mức độ khác nhau.</p>
    </div>

    <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
      <div v-for="type in hollandTypes" :key="type.code" class="bg-white p-6 rounded-2xl shadow-sm border border-gray-100 hover:shadow-md transition-shadow">
        <div class="w-14 h-14 rounded-full flex items-center justify-center text-2xl font-black mb-4 text-white shadow-inner" :class="type.color">
          {{ type.code }}
        </div>
        <h3 class="text-xl font-bold text-gray-900 mb-2">{{ type.name }}</h3>
        <p class="text-gray-600 text-sm leading-relaxed">{{ type.desc }}</p>
      </div>
    </div>

  </div>
</template>

<script setup>
const hollandTypes = [
  { code: 'R', name: 'Kỹ thuật (Realistic)', color: 'bg-red-500', desc: 'Người thực tế, thích hành động hơn là suy nghĩ lý thuyết. Thích làm việc với công cụ, máy móc, thể thao, thiên nhiên và có khả năng sửa chữa, khéo léo.' },
  { code: 'I', name: 'Nghiên cứu (Investigative)', color: 'bg-orange-500', desc: 'Người tư duy, thích quan sát, tìm tòi, phân tích và giải quyết các vấn đề phức tạp. Họ đam mê khoa học, logic và làm việc độc lập.' },
  { code: 'A', name: 'Nghệ thuật (Artistic)', color: 'bg-yellow-500', desc: 'Người sáng tạo, giàu trí tưởng tượng, không thích sự khuôn mẫu. Họ thích làm việc trong các lĩnh vực âm nhạc, thiết kế, văn chương và nghệ thuật.' },
  { code: 'S', name: 'Xã hội (Social)', color: 'bg-green-500', desc: 'Người thích giúp đỡ, thân thiện và thấu cảm. Họ xuất sắc trong việc giảng dạy, tư vấn, chăm sóc sức khỏe và làm việc tương tác với con người.' },
  { code: 'E', name: 'Quản lý (Enterprising)', color: 'bg-blue-500', desc: 'Người có khả năng lãnh đạo, thuyết phục và giao tiếp tốt. Họ thích môi trường cạnh tranh, kinh doanh, chính trị và sẵn sàng chấp nhận rủi ro.' },
  { code: 'C', name: 'Nghiệp vụ (Conventional)', color: 'bg-purple-500', desc: 'Người có tổ chức, cẩn thận, tỉ mỉ và thích làm việc với các con số, dữ liệu. Họ chuộng sự rõ ràng, nề nếp và môi trường văn phòng.' }
]
</script>