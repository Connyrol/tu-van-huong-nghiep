<template>
  <div class="bg-white min-h-screen">
    
    <!-- HEADER -->
    <section class="py-20 px-4 sm:px-6 bg-blue-50 border-b border-blue-100 text-center">
      <div class="max-w-4xl mx-auto">
        <div class="inline-block bg-blue-200 text-blue-800 font-bold px-4 py-1.5 rounded-full text-sm mb-6 tracking-wider uppercase">
          Khám Phá Bản Thân
        </div>
        <h1 class="text-4xl md:text-5xl font-extrabold text-blue-900 mb-6 tracking-tight">Trắc nghiệm Mật mã Holland (RIASEC)</h1>
        <p class="text-lg text-blue-800 leading-relaxed font-medium">
          Học thuyết Holland được phát triển bởi Tiến sĩ Tâm lý học người Mỹ - John Holland. Ông tin rằng sự nghiệp thành công và sự hài lòng trong công việc phụ thuộc vào sự phù hợp giữa <strong>tính cách cá nhân</strong> và <strong>môi trường làm việc</strong>.
        </p>
      </div>
    </section>

    <!-- DANH SÁCH 6 NHÓM TÍNH CÁCH -->
    <section class="max-w-7xl mx-auto py-20 px-4 sm:px-6 lg:px-8">
      <div class="mb-14 text-center">
        <h2 class="text-3xl font-extrabold text-gray-900 mb-4">6 Nhóm Tính Cách Holland</h2>
        <p class="text-gray-500 text-lg">Mỗi chúng ta đều mang trong mình sự kết hợp của 6 nhóm tính cách này với các mức độ khác nhau.</p>
      </div>

      <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8">
        <div v-for="type in hollandTypes" :key="type.code" class="bg-white p-8 rounded-3xl shadow-sm border border-gray-100 hover:shadow-lg transition-all duration-300 hover:-translate-y-1">
          <div class="w-16 h-16 rounded-2xl flex items-center justify-center text-2xl font-black mb-6 text-white shadow-md transform rotate-3" :class="type.color">
            {{ type.code }}
          </div>
          <h3 class="text-2xl font-bold text-gray-900 mb-4">{{ type.name }}</h3>
          <p class="text-gray-600 leading-relaxed text-justify">{{ type.desc }}</p>
        </div>
      </div>
    </section>

    <!-- NÚT BẮT ĐẦU NẰM Ở CUỐI TRANG -->
    <section class="bg-gray-50 py-20 px-4 text-center border-t border-gray-200">
      <h2 class="text-3xl font-extrabold text-gray-900 mb-8">Bạn đã sẵn sàng giải mã bản thân?</h2>
      <NuxtLink to="/holland-test/start" class="inline-block bg-blue-600 text-white font-extrabold text-xl px-12 py-5 rounded-full shadow-lg hover:bg-blue-700 hover:shadow-xl transition-all transform hover:-translate-y-1">
        Bắt đầu làm bài ngay 🚀
      </NuxtLink>
    </section>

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