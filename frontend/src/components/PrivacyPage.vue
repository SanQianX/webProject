<template>
  <div class="bg-gray-50 min-h-screen">
    <!-- 头部导航 -->
    <header class="bg-white border-b border-gray-200 py-3 px-4 shadow-sm sticky top-0 z-10">
      <div class="max-w-6xl mx-auto flex justify-between items-center">
        <button 
          class="text-gray-600 hover:text-primary transition-colors"
          @click="goBack"
        >
          <i class="fa fa-arrow-left"></i>
        </button>
        <h1 class="text-xl font-bold text-primary">隐私政策</h1>
        <div></div>
      </div>
    </header>

    <!-- 主内容区 -->
    <main class="px-4 py-6 max-w-4xl mx-auto">
      <div class="bg-white rounded-xl p-6 card-shadow">
        <!-- 政策标题与更新时间 -->
        <div class="text-center mb-8">
          <h2 class="text-xl font-bold text-gray-800">数据恢复服务隐私政策</h2>
          <p class="text-gray-500 text-sm mt-2">版本号：V1.0.0 | 最后更新时间：2025年9月4日</p>
          <p class="text-gray-600 text-sm mt-1">本政策旨在说明我们如何收集、使用、存储和保护您的个人信息</p>
        </div>

        <!-- 政策内容 -->
        <div class="space-y-6 text-gray-700">
          <!-- 1. 收集的信息 -->
          <section>
            <h3 class="text-lg font-medium text-gray-800 mb-3">1. 我们收集的信息</h3>
            <p class="text-sm leading-relaxed mb-2">
              1.1 必要服务信息：为提供数据恢复服务，我们需收集您的基础联系信息（如手机号/微信）、设备信息（如设备型号、故障描述）、数据需求信息（如目标数据类型、重要程度），上述信息仅用于服务沟通及进度告知。
            </p>
            <p class="text-sm leading-relaxed mb-2">
              1.2 支付相关信息：若您选择付费服务，支付过程中可能涉及您的支付账户信息（如微信/支付宝账号），该信息由第三方支付平台处理，我们不存储您的完整支付账户信息，仅记录支付状态及交易单号用于对账。
            </p>
            <p class="text-sm leading-relaxed">
              1.3 非个人信息：我们可能收集服务使用数据（如服务类型选择、页面访问时长），该类信息已匿名化处理，不关联您的个人身份，仅用于优化服务体验。
            </p>
          </section>

          <!-- 2. 信息使用 -->
          <section>
            <h3 class="text-lg font-medium text-gray-800 mb-3">2. 信息的使用方式</h3>
            <p class="text-sm leading-relaxed mb-2">
              2.1 提供服务：使用您的联系信息与您沟通服务细节，使用设备及数据需求信息为您制定恢复方案，完成检测与恢复操作。
            </p>
            <p class="text-sm leading-relaxed mb-2">
              2.2 服务优化：通过匿名化的服务使用数据，分析用户需求，优化服务流程（如缩短检测时间、增加支持的设备类型）。
            </p>
            <p class="text-sm leading-relaxed mb-2">
              2.3 合规要求：在法律法规要求或行政/司法部门调查时，依法提供必要的信息（需提供合法调查文书）。
            </p>
            <p class="text-sm leading-relaxed">
              2.4 我们不会将您的个人信息用于本政策未说明的其他用途，未经您许可不会向第三方共享您的个人信息（法律法规要求除外）。
            </p>
          </section>

          <!-- 3. 存储与保护 -->
          <section>
            <h3 class="text-lg font-medium text-gray-800 mb-3">3. 信息的存储与保护</h3>
            <p class="text-sm leading-relaxed mb-2">
              3.1 存储期限：<br>
              &nbsp;&nbsp;（1）个人联系信息：服务完成后保留3个月（用于处理可能的售后问题），之后自动删除；<br>
              &nbsp;&nbsp;（2）设备及数据需求信息：服务完成后保留1个月，之后自动删除；<br>
              &nbsp;&nbsp;（3）恢复的数据：用户确认接收且无异议后，72小时内删除所有备份，不保留用户的恢复数据。
            </p>
            <p class="text-sm leading-relaxed">
              3.2 保护措施：<br>
              &nbsp;&nbsp;（1）技术层面：采用数据加密（传输加密+存储加密）、访问权限控制（仅授权工程师可访问）、操作日志记录（所有信息访问操作均留痕）；<br>
              &nbsp;&nbsp;（2）管理层面：所有员工签署保密协议，定期开展隐私保护培训，严禁泄露用户信息；<br>
              &nbsp;&nbsp;（3）物理层面：存储用户信息的服务器部署在安全机房，配备防火墙及入侵检测系统。
            </p>
          </section>

          <!-- 4. 用户权利 -->
          <section>
            <h3 class="text-lg font-medium text-gray-800 mb-3">4. 您的权利</h3>
            <p class="text-sm leading-relaxed mb-2">
              4.1 知情权：您有权了解我们收集的您的个人信息类型、使用方式及存储期限，可通过客服申请查询。
            </p>
            <p class="text-sm leading-relaxed mb-2">
              4.2 更正权：若您的个人信息（如手机号）发生变更，可联系客服更正，确保服务沟通顺畅。
            </p>
            <p class="text-sm leading-relaxed mb-2">
              4.3 删除权：服务完成且超过存储期限后，您可申请立即删除您的个人信息；若服务未完成，您可申请终止服务并删除已收集的个人信息（需承担已产生的服务成本）。
            </p>
            <p class="text-sm leading-relaxed">
              4.4 撤回同意权：您可随时撤回对个人信息收集使用的同意（通过客服申请），但撤回同意可能导致服务无法继续提供。
            </p>
          </section>

          <!-- 5. 第三方服务 -->
          <section>
            <h3 class="text-lg font-medium text-gray-800 mb-3">5. 第三方服务说明</h3>
            <p class="text-sm leading-relaxed mb-2">
              5.1 支付服务：我们使用第三方支付平台（如微信支付、支付宝）处理支付业务，该类平台的隐私政策请参考其官方说明，我们不对第三方平台的信息处理行为承担责任。
            </p>
            <p class="text-sm leading-relaxed mb-2">
              5.2 客服工具：我们使用第三方客服工具（如在线聊天系统）提供客服服务，该工具仅用于信息传递，不存储您的核心个人信息（如恢复数据、完整联系方式）。
            </p>
            <p class="text-sm leading-relaxed">
              5.3 我们仅会选择符合隐私保护要求的第三方合作，并监督其信息处理行为，确保您的信息安全。
            </p>
          </section>

          <!-- 6. 政策变更 -->
          <section>
            <h3 class="text-lg font-medium text-gray-800 mb-3">6. 政策变更与通知</h3>
            <p class="text-sm leading-relaxed mb-2">
              6.1 我们可能根据法律法规变化或业务调整修订本政策，修订后的政策将在官网“隐私政策”页面公示，公示后7天内无异议即生效。
            </p>
            <p class="text-sm leading-relaxed">
              6.2 若政策修订涉及您的核心权益（如信息收集范围扩大、存储期限延长），我们将通过您预留的联系方式（如短信、微信）单独通知，您可在收到通知后7天内提出异议，未提出异议视为同意修订后的政策。
            </p>
          </section>

          <!-- 7. 联系我们 -->
          <section>
            <h3 class="text-lg font-medium text-gray-800 mb-3">7. 联系我们</h3>
            <p class="text-sm leading-relaxed">
              若您对本隐私政策有疑问，或需要行使您的信息权利（如查询、删除个人信息），可通过以下方式联系我们：<br>
              &nbsp;&nbsp;（1）客服电话：400-123-4567（工作时间：9:00-22:00）；<br>
              &nbsp;&nbsp;（2）微信客服：扫描“联系客服”页面的二维码添加；<br>
              &nbsp;&nbsp;（3）邮件：privacy@datarecovery.com（我们将在3个工作日内回复）。
            </p>
          </section>
        </div>

        <!-- 政策确认 -->
        <div class="mt-10 flex flex-col sm:flex-row justify-center gap-4">
          <button 
            class="px-6 py-2 border border-gray-200 text-gray-600 rounded-lg hover:bg-gray-50 transition-colors"
            @click="goBack"
          >
            暂不同意
          </button>
          <button 
            class="px-6 py-2 bg-primary text-white rounded-lg hover:bg-primary/90 transition-colors"
            @click="confirmPrivacy"
          >
            我已阅读并同意上述隐私政策
          </button>
        </div>
      </div>
    </main>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'

const router = useRouter()

// 确认同意隐私政策
const confirmPrivacy = () => {
  // 存储同意状态（实际项目中可存入localStorage或后端）
  localStorage.setItem('agreedPrivacy', 'true')
  // 跳转回上一页或目标页面
  router.back()
}

// 返回上一页
const goBack = () => {
  router.back()
}
</script>

<style scoped>
.text-primary { color: #2563eb; }
.card-shadow { box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1), 0 2px 4px -1px rgba(0, 0, 0, 0.06); }
</style>
    