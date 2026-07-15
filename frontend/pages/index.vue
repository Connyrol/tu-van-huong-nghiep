<template>
  <div class="font-sans text-gray-800 bg-white">
    
    <!-- 1. PHẦN GIỚI THIỆU CHI TIẾT (Hero Section) -->
    <section class="bg-blue-50 py-20 px-4 sm:px-6 border-b border-blue-100">
      <div class="max-w-4xl mx-auto text-center">
        <h1 class="text-4xl md:text-5xl font-extrabold text-blue-900 mb-6 tracking-tight">Khởi Tạo Tương Lai Cùng CareerGuide</h1>
        <p class="text-gray-600 text-lg leading-relaxed mb-10">
          CareerGuide là hệ thống hỗ trợ định hướng sự nghiệp toàn diện dành cho học sinh và sinh viên. 
          Thay vì phân vân giữa nhiều lựa chọn, hệ thống cung cấp công cụ đánh giá tính cách khoa học, trợ lý ảo AI phân tích dữ liệu 24/7 và nền tảng kết nối trực tiếp với các chuyên gia giáo dục. 
          Từ đó, người dùng có cơ sở thực tế để đưa ra quyết định chính xác về ngành học và con đường công việc tương lai.
        </p>
        <div class="flex flex-col sm:flex-row justify-center gap-4">
          <NuxtLink to="/holland-test/start" class="bg-blue-600 text-white font-bold px-8 py-3.5 rounded-full hover:bg-blue-700 transition-colors shadow-md text-lg">
            Làm Trắc Nghiệm Holland
          </NuxtLink>
          <NuxtLink to="/consultants" class="bg-white text-blue-600 border-2 border-blue-600 font-bold px-8 py-3.5 rounded-full hover:bg-blue-50 transition-colors shadow-sm text-lg">
            Gặp Gỡ Chuyên Gia
          </NuxtLink>
        </div>
      </div>
    </section>

    <!-- 2. VÌ SAO CHỌN CAREERGUIDE (4 Phần) -->
    <section class="py-20 px-4 sm:px-6">
      <div class="max-w-7xl mx-auto">
        <h2 class="text-3xl font-extrabold text-center text-gray-900 mb-12">Vì sao chọn CareerGuide?</h2>
        <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-8">
          
          <div class="bg-white p-8 rounded-2xl shadow-sm border border-gray-100 text-center hover:-translate-y-1 transition-transform">
            <div class="w-16 h-16 bg-blue-100 text-blue-600 rounded-full flex items-center justify-center text-3xl mx-auto mb-6">🧩</div>
            <h3 class="text-xl font-bold text-gray-800 mb-3">Trắc nghiệm Holland</h3>
            <p class="text-gray-600 text-sm">Công cụ đánh giá nhóm tính cách nghề nghiệp chuẩn quốc tế, giúp xác định rõ điểm mạnh cá nhân.</p>
          </div>

          <div class="bg-white p-8 rounded-2xl shadow-sm border border-gray-100 text-center hover:-translate-y-1 transition-transform">
            <div class="w-16 h-16 bg-blue-100 text-blue-600 rounded-full flex items-center justify-center text-3xl mx-auto mb-6">👨‍🏫</div>
            <h3 class="text-xl font-bold text-gray-800 mb-3">Chuyên gia 1:1</h3>
            <p class="text-gray-600 text-sm">Kết nối và đặt lịch tư vấn trực tiếp với các chuyên gia để nhận lời khuyên bám sát thực tế thị trường.</p>
          </div>

          <div class="bg-white p-8 rounded-2xl shadow-sm border border-gray-100 text-center hover:-translate-y-1 transition-transform">
            <div class="w-16 h-16 bg-blue-100 text-blue-600 rounded-full flex items-center justify-center text-3xl mx-auto mb-6">🤖</div>
            <h3 class="text-xl font-bold text-gray-800 mb-3">Trợ lý AI Tư vấn</h3>
            <p class="text-gray-600 text-sm">Hệ thống AI phân tích dữ liệu bài test để trả lời câu hỏi và đưa ra gợi ý ngành nghề nhanh chóng 24/7.</p>
          </div>

          <div class="bg-white p-8 rounded-2xl shadow-sm border border-gray-100 text-center hover:-translate-y-1 transition-transform">
            <div class="w-16 h-16 bg-blue-100 text-blue-600 rounded-full flex items-center justify-center text-3xl mx-auto mb-6">📚</div>
            <h3 class="text-xl font-bold text-gray-800 mb-3">Tài nguyên phong phú</h3>
            <p class="text-gray-600 text-sm">Danh mục tổng hợp các trường đại học, ngành đào tạo và khóa học kỹ năng được phân loại rõ ràng.</p>
          </div>

        </div>
      </div>
    </section>

    <!-- 3. QUY TRÌNH 3 BƯỚC ĐƠN GIẢN -->
    <section class="py-20 px-4 sm:px-6 bg-gray-50 border-y border-gray-200">
      <div class="max-w-5xl mx-auto">
        <h2 class="text-3xl font-extrabold text-center text-gray-900 mb-12">Hiểu rõ bản thân chỉ với 3 bước đơn giản</h2>
        <div class="flex flex-col md:flex-row justify-between items-center gap-8 relative">
          
          <div class="flex flex-col items-center text-center w-full md:w-1/3 relative z-10">
            <div class="w-20 h-20 bg-blue-600 text-white rounded-full flex items-center justify-center text-2xl font-bold mb-4 shadow-lg border-4 border-white">1</div>
            <h3 class="text-lg font-bold text-gray-800 mb-2">Thực hiện kiểm tra</h3>
            <p class="text-gray-600 text-sm">Hoàn thành bài trắc nghiệm Holland để lấy mã tính cách nghề nghiệp.</p>
          </div>

          <div class="hidden md:block absolute top-10 left-1/6 right-1/6 h-1 bg-blue-200 -z-0"></div>

          <div class="flex flex-col items-center text-center w-full md:w-1/3 relative z-10">
            <div class="w-20 h-20 bg-blue-600 text-white rounded-full flex items-center justify-center text-2xl font-bold mb-4 shadow-lg border-4 border-white">2</div>
            <h3 class="text-lg font-bold text-gray-800 mb-2">Phân tích bằng AI</h3>
            <p class="text-gray-600 text-sm">Sử dụng chatbot AI để nhận đánh giá chi tiết và gợi ý ngành nghề tương ứng.</p>
          </div>

          <div class="flex flex-col items-center text-center w-full md:w-1/3 relative z-10">
            <div class="w-20 h-20 bg-blue-600 text-white rounded-full flex items-center justify-center text-2xl font-bold mb-4 shadow-lg border-4 border-white">3</div>
            <h3 class="text-lg font-bold text-gray-800 mb-2">Trao đổi với Cố vấn</h3>
            <p class="text-gray-600 text-sm">Đặt lịch hẹn với chuyên gia để chốt lộ trình học tập và làm việc cụ thể.</p>
          </div>

        </div>
      </div>
    </section>

    <!-- 4. ĐỘI NGŨ CỐ VẤN ĐỒNG HÀNH -->
    <section class="py-20 px-4 sm:px-6">
      <div class="max-w-6xl mx-auto">
        <div class="grid grid-cols-1 lg:grid-cols-2 gap-12 items-center">
          <div class="bg-gray-100 rounded-3xl overflow-hidden shadow-lg border border-gray-200 aspect-[4/3]">
            <!-- Chỗ trống để chèn ảnh từ trên mạng -->
            <img src="https://images.unsplash.com/photo-1573164713988-8665fc963095?ixlib=rb-4.0.3&auto=format&fit=crop&w=1000&q=80" alt="Đội ngũ cố vấn" class="w-full h-full object-cover" />
          </div>
          <div>
            <h2 class="text-3xl font-extrabold text-blue-900 mb-6">Đội ngũ cố vấn đồng hành</h2>
            <p class="text-gray-600 leading-relaxed text-lg mb-6 text-justify">
              Chất lượng tư vấn là ưu tiên hàng đầu tại CareerGuide. Các chuyên gia trong hệ thống được lựa chọn dựa trên năng lực và kinh nghiệm thực tế. 
            </p>
            <p class="text-gray-600 leading-relaxed text-lg mb-8 text-justify">
              Không chỉ uy tín, giàu kinh nghiệm trong lĩnh vực tư vấn và giáo dục hướng nghiệp, đội ngũ giảng viên có thế mạnh trong lĩnh vực quản lý kinh doanh, nhân sự, đào tạo kỹ năng, công tác xã hội…[cite: 2]. Điều này đảm bảo mọi thắc mắc của bạn đều được giải đáp bằng những góc nhìn đa chiều và chuyên môn cao nhất.
            </p>
            <NuxtLink to="/consultants" class="inline-flex items-center gap-2 text-blue-600 font-bold hover:text-blue-800 hover:underline">
              Xem danh sách chuyên gia
              <svg xmlns="http://www.w3.org/2000/svg" class="h-5 w-5" viewBox="0 0 20 20" fill="currentColor"><path fill-rule="evenodd" d="M12.293 5.293a1 1 0 011.414 0l4 4a1 1 0 010 1.414l-4 4a1 1 0 01-1.414-1.414L14.586 11H3a1 1 0 110-2h11.586l-2.293-2.293a1 1 0 010-1.414z" clip-rule="evenodd" /></svg>
            </NuxtLink>
          </div>
        </div>
      </div>
    </section>

    <!-- 5. TÀI NGUYÊN (Cấu trúc 3 thẻ ảnh trên, chữ dưới) -->
    <section class="py-20 px-4 sm:px-6 bg-blue-50/30">
      <div class="max-w-6xl mx-auto">
        <div class="text-center mb-12">
          <h2 class="text-3xl font-extrabold text-blue-900 mb-4">Hệ thống Tài nguyên Đa dạng</h2>
          <p class="text-gray-600 text-lg">Cung cấp dữ liệu chi tiết, đáp ứng nhu cầu tra cứu thông tin nghề nghiệp của học sinh.</p>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-3 gap-8">
          
          <!-- Thẻ 1 -->
          <div class="bg-white rounded-2xl overflow-hidden shadow-md border border-gray-100 flex flex-col h-full">
            <div class="h-48 bg-gray-200">
              <!-- Link ảnh do bạn cung cấp sau -->
              <img src="https://images.unsplash.com/photo-1434030216411-0b793f4b4173?ixlib=rb-4.0.3&auto=format&fit=crop&w=600&q=80" alt="Ngành học" class="w-full h-full object-cover" />
            </div>
            <div class="p-6 flex-1 flex flex-col">
              <div class="text-yellow-500 mb-3">
                <svg xmlns="http://www.w3.org/2000/svg" class="h-8 w-8" fill="none" viewBox="0 0 24 24" stroke="currentColor"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 6.253v13m0-13C10.832 5.477 9.246 5 7.5 5S4.168 5.477 3 6.253v13C4.168 18.477 5.754 18 7.5 18s3.332.477 4.5 1.253m0-13C13.168 5.477 14.754 5 16.5 5c1.747 0 3.332.477 4.5 1.253v13C19.832 18.477 18.247 18 16.5 18c-1.746 0-3.332.477-4.5 1.253" /></svg>
              </div>
              <h3 class="text-xl font-bold text-gray-800 mb-3">Ngành học</h3>
              <p class="text-gray-600 text-sm mb-4">Mô tả chi tiết về các nhóm ngành đào tạo, định hướng công việc và yêu cầu năng lực thực tế đối với từng ngành nghề cụ thể.</p>
            </div>
          </div>

          <!-- Thẻ 2 -->
          <div class="bg-white rounded-2xl overflow-hidden shadow-md border border-gray-100 flex flex-col h-full">
            <div class="h-48 bg-gray-200">
              <!-- Link ảnh do bạn cung cấp sau -->
              <img src="https://images.unsplash.com/photo-1541339907198-e08756dedf3f?ixlib=rb-4.0.3&auto=format&fit=crop&w=600&q=80" alt="Trường học" class="w-full h-full object-cover" />
            </div>
            <div class="p-6 flex-1 flex flex-col">
              <div class="text-green-500 mb-3">
                <svg xmlns="http://www.w3.org/2000/svg" class="h-8 w-8" fill="none" viewBox="0 0 24 24" stroke="currentColor"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 21V5a2 2 0 00-2-2H7a2 2 0 00-2 2v16m14 0h2m-2 0h-5m-9 0H3m2 0h5M9 7h1m-1 4h1m4-4h1m-1 4h1m-5 10v-5a1 1 0 011-1h2a1 1 0 011 1v5m-4 0h4" /></svg>
              </div>
              <h3 class="text-xl font-bold text-gray-800 mb-3">Trường Đại học</h3>
              <p class="text-gray-600 text-sm mb-4">Danh sách các cơ sở giáo dục đại học uy tín, được phân bổ theo khu vực địa lý để dễ dàng tìm kiếm và lựa chọn.</p>
            </div>
          </div>

          <!-- Thẻ 3 -->
          <div class="bg-white rounded-2xl overflow-hidden shadow-md border border-gray-100 flex flex-col h-full">
            <div class="h-48 bg-gray-200">
              <!-- Link ảnh do bạn cung cấp sau -->
              <img src="https://images.unsplash.com/photo-1516321318423-f06f85e504b3?ixlib=rb-4.0.3&auto=format&fit=crop&w=600&q=80" alt="Khóa học" class="w-full h-full object-cover" />
            </div>
            <div class="p-6 flex-1 flex flex-col">
              <div class="text-orange-500 mb-3">
                <svg xmlns="http://www.w3.org/2000/svg" class="h-8 w-8" fill="none" viewBox="0 0 24 24" stroke="currentColor"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M14.752 11.168l-3.197-2.132A1 1 0 0010 9.87v4.263a1 1 0 001.555.832l3.197-2.132a1 1 0 000-1.664z" /><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M21 12a9 9 0 11-18 0 9 9 0 0118 0z" /></svg>
              </div>
              <h3 class="text-xl font-bold text-gray-800 mb-3">Khóa học</h3>
              <p class="text-gray-600 text-sm mb-4">Các khóa học bổ trợ kỹ năng mềm và kỹ năng chuyên môn, dành riêng cho học sinh cấp 3 và sinh viên.</p>
            </div>
          </div>

        </div>
      </div>
    </section>

    <!-- 6. THÔNG TIN LIÊN HỆ (Footer Bar) -->
    <footer class="bg-blue-800 text-white">
      <div class="max-w-7xl mx-auto px-4 py-4 sm:px-6 flex flex-col md:flex-row justify-between items-center gap-4 text-sm font-medium">
        
        <div class="flex items-center gap-2">
          <div class="bg-white/20 p-1.5 rounded text-white">
            <svg xmlns="http://www.w3.org/2000/svg" class="h-5 w-5" viewBox="0 0 20 20" fill="currentColor"><path fill-rule="evenodd" d="M10 2a4 4 0 00-4 4v1H5a1 1 0 00-.994.89l-1 9A1 1 0 004 18h12a1 1 0 00.994-1.11l-1-9A1 1 0 0015 7h-1V6a4 4 0 00-4-4zm2 5V6a2 2 0 10-4 0v1h4zm-6 3a1 1 0 112 0 1 1 0 01-2 0zm7-1a1 1 0 100 2 1 1 0 000-2z" clip-rule="evenodd" /></svg>
          </div>
          <span class="font-bold tracking-wider">CAREERGUIDE</span>
        </div>

        <div class="flex flex-col md:flex-row items-center gap-4 md:gap-8 opacity-90">
          
          <div class="flex items-center gap-2">
            <svg xmlns="http://www.w3.org/2000/svg" class="h-5 w-5" fill="currentColor" viewBox="0 0 24 24"><path d="M22.675 0h-21.35C.597 0 0 .597 0 1.325v21.351C0 23.403.597 24 1.325 24H12.82v-9.294H9.692v-3.622h3.128V8.413c0-3.1 1.893-4.788 4.659-4.788 1.325 0 2.463.099 2.795.143v3.24l-1.918.001c-1.504 0-1.795.715-1.795 1.763v2.313h3.587l-.467 3.622h-3.12V24h6.116c.73 0 1.323-.597 1.323-1.324V1.325C24 .597 23.403 0 22.675 0z"/></svg>
            <a href="#" class="hover:underline">facebook.com/hieu.le.649049</a>
          </div>

          <div class="flex items-center gap-2">
            <svg xmlns="http://www.w3.org/2000/svg" class="h-5 w-5" fill="none" viewBox="0 0 24 24" stroke="currentColor"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 8l7.89 5.26a2 2 0 002.22 0L21 8M5 19h14a2 2 0 002-2V7a2 2 0 00-2-2H5a2 2 0 00-2 2v10a2 2 0 002 2z" /></svg>
            <span>dtc225190010@ictu.edu.vn</span>
          </div>

          <div class="flex items-center gap-2">
            <svg xmlns="http://www.w3.org/2000/svg" class="h-5 w-5" fill="none" viewBox="0 0 24 24" stroke="currentColor"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 5a2 2 0 012-2h3.28a1 1 0 01.948.684l1.498 4.493a1 1 0 01-.502 1.21l-2.257 1.13a11.042 11.042 0 005.516 5.516l1.13-2.257a1 1 0 011.21-.502l4.493 1.498a1 1 0 01.684.949V19a2 2 0 01-2 2h-1C9.716 21 3 14.284 3 6V5z" /></svg>
            <span>0372624608</span>
          </div>

        </div>

      </div>
    </footer>

  </div>
</template>

<script setup>
definePageMeta({
  title: 'Trang Chủ'
})
</script>