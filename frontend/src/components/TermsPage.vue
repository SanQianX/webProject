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
        <h1 class="text-xl font-bold text-primary">服务条款</h1>
        <div></div>
      </div>
    </header>

    <!-- 主内容区 -->
    <main class="px-4 py-6 max-w-4xl mx-auto">
      <div class="bg-white rounded-xl p-6 card-shadow">
        <!-- 条款标题与更新时间 -->
        <div class="text-center mb-8">
          <h2 class="text-xl font-bold text-gray-800">数据恢复服务条款</h2>
          <p class="text-gray-500 text-sm mt-2">版本号：V1.0.0 | 最后更新时间：2025年9月4日</p>
          <p class="text-gray-600 text-sm mt-1">请您仔细阅读本条款，使用服务即视为同意本条款全部内容</p>
        </div>

        <!-- 条款内容 -->
        <div class="space-y-6 text-gray-700">
          <!-- 1. 服务范围 -->
          <section>
            <h3 class="text-lg font-medium text-gray-800 mb-3">1. 服务范围与定义</h3>
            <p class="text-sm leading-relaxed mb-2">
              1.1 “服务”指本平台提供的数据恢复相关服务，包括但不限于：存储设备检测（硬盘、存储卡、U盘等）、数据提取、数据修复、数据交付等操作。
            </p>
            <p class="text-sm leading-relaxed mb-2">
              1.2 “用户”指使用本服务的个人或企业，需确保对所提供的存储设备及数据拥有合法所有权或使用权，若因数据权属问题引发纠纷，由用户承担全部责任。
            </p>
            <p class="text-sm leading-relaxed">
              1.3 不支持的服务范围：（1）涉及违法违规的数据恢复（如盗版文件、色情内容、侵权数据等）；（2）物理损坏严重无法读取的设备（如芯片烧毁、盘片碎裂）；（3）用户未授权的第三方设备数据恢复。
            </p>
          </section>

          <!-- 2. 服务流程 -->
          <section>
            <h3 class="text-lg font-medium text-gray-800 mb-3">2. 服务流程与费用</h3>
            <p class="text-sm leading-relaxed mb-2">
              2.1 服务流程：（1）用户提交服务申请并提供设备信息；（2）平台工程师检测设备并评估恢复可行性及费用；（3）用户确认报价并支付费用（或预付定金）；（4）工程师执行恢复操作；（5）用户验证数据并确认交付；（6）完成服务并提供售后保障。
            </p>
            <p class="text-sm leading-relaxed mb-2">
              2.2 费用说明：（1）检测费用：基础检测69-89元（无论是否恢复成功均收取）；（2）恢复费用：根据恢复难度和数据量定价，具体以工程师评估为准；（3）加急费用：选择加急服务需额外支付50%-100%基础恢复费用；（4）退款规则：恢复失败（指可恢复文件数量低于评估值的50%）全额退还恢复费用，检测费用不退还。
            </p>
            <p class="text-sm leading-relaxed">
              2.3 支付方式：支持微信支付、支付宝、银行卡转账等方式，支付完成后视为服务协议生效，平台开始提供服务。
            </p>
          </section>

          <!-- 3. 用户责任 -->
          <section>
            <h3 class="text-lg font-medium text-gray-800 mb-3">3. 用户权利与责任</h3>
            <p class="text-sm leading-relaxed mb-2">
              3.1 用户权利：（1）了解服务进度及数据恢复情况；（2）验证恢复数据的完整性和可用性；（3）对恢复结果不满意时申请售后或退款（符合退款规则）；（4）要求平台保护个人信息及数据安全（详见《隐私政策》）。
            </p>
            <p class="text-sm leading-relaxed">
              3.2 用户责任：（1）提供真实、准确的设备信息及故障描述；（2）确保所恢复数据的合法性，承担因数据违法违规导致的法律责任；（3）配合工程师完成检测及恢复操作（如提供设备密码、描述故障细节）；（4）在服务完成后及时验证数据，超过7天未反馈视为默认同意恢复结果。
            </p>
          </section>

          <!-- 4. 平台责任 -->
          <section>
            <h3 class="text-lg font-medium text-gray-800 mb-3">4. 平台权利与责任</h3>
            <p class="text-sm leading-relaxed mb-2">
              4.1 平台权利：（1）对用户提供的设备及数据进行检测和评估，判断是否可恢复；（2）对涉及违法违规的数据拒绝提供服务；（3）在用户未支付费用或违反本条款时暂停或终止服务；（4）根据业务调整修订本条款（需提前7天公示）。
            </p>
            <p class="text-sm leading-relaxed">
              4.2 平台责任：（1）按照服务流程提供专业、高效的恢复服务；（2）保护用户个人信息及恢复数据的安全，不泄露、不滥用（详见《隐私政策》）；（3）在服务完成后提供7天售后保障（如数据损坏、缺失可免费重新恢复）；（4）如实告知用户恢复可行性、费用及时间，不隐瞒重要信息。
            </p>
          </section>

          <!-- 5. 数据安全 -->
          <section>
            <h3 class="text-lg font-medium text-gray-800 mb-3">5. 数据安全与保密</h3>
            <p class="text-sm leading-relaxed mb-2">
              5.1 平台采用加密传输、权限控制、操作日志等技术手段，保障用户数据在恢复过程中的安全，防止数据泄露或损坏。
            </p>
            <p class="text-sm leading-relaxed mb-2">
              5.2 所有工程师签署保密协议，严禁以任何形式泄露用户数据，若因平台原因导致数据泄露，平台承担相应法律责任及赔偿（具体赔偿标准以实际损失为准，最高不超过服务费用的10倍）。
            </p>
            <p class="text-sm leading-relaxed">
              5.3 服务完成后，平台在用户确认接收数据且无异议的72小时内，删除所有备份数据，不保留用户的恢复数据（法律法规要求留存的除外）。
            </p>
          </section>

          <!-- 6. 免责条款 -->
          <section>
            <h3 class="text-lg font-medium text-gray-800 mb-3">6. 免责条款</h3>
            <p class="text-sm leading-relaxed mb-2">
              6.1 因不可抗力（如自然灾害、停电、网络故障）导致服务延迟或无法完成的，平台不承担责任，但需及时告知用户并协商解决方案（如延长服务时间、减免部分费用）。
            </p>
            <p class="text-sm leading-relaxed mb-2">
              6.2 因用户原因（如提供虚假信息、设备二次损坏、未配合操作）导致恢复失败或服务延迟的，平台不承担责任，已收取的费用不予退还。
            </p>
            <p class="text-sm leading-relaxed">
              6.3 对于已删除超过6个月、多次覆盖写入或物理损坏严重的设备，平台不保证恢复成功率，若恢复失败仅退还恢复费用，检测费用不退还。
            </p>
          </section>

          <!-- 7. 条款生效与变更 -->
          <section>
            <h3 class="text-lg font-medium text-gray-800 mb-3">7. 条款生效与变更</h3>
            <p class="text-sm leading-relaxed mb-2">
              7.1 本条款自用户支付服务费用或提交服务申请之日起生效，直至服务完成且售后保障期结束。
            </p>
            <p class="text-sm leading-relaxed">
              7.2 平台有权根据法律法规变化或业务调整修订本条款，修订后的条款将在平台“服务条款”页面公示，公示后7天内无异议即生效；若修订涉及用户核心权益（如费用上涨、服务范围缩减），平台将通过用户预留的联系方式单独通知。
            </p>
          </section>

          <!-- 8. 争议解决 -->
          <section>
            <h3 class="text-lg font-medium text-gray-800 mb-3">8. 争议解决</h3>
            <p class="text-sm leading-relaxed">
              8.1 若用户与平台就服务产生争议，应首先通过友好协商解决；协商不成的，任何一方可向平台所在地有管辖权的人民法院提起诉讼（平台所在地：XX省XX市XX区）。
            </p>
            <p class="text-sm leading-relaxed">
              8.2 本条款的成立、生效、履行、解释及纠纷解决，适用中华人民共和国法律（不包括冲突法规则）。
            </p>
          </section>
        </div>

        <!-- 条款确认（如需用户同意时使用） -->
        <div class="mt-10 flex flex-col sm:flex-row justify-center gap-4">
          <button 
            class="px-6 py-2 border border-gray-200 text-gray-600 rounded-lg hover:bg-gray-50 transition-colors"
            @click="goBack"
          >
            暂不同意
          </button>
          <button 
            class="px-6 py-2 bg-primary text-white rounded-lg hover:bg-primary/90 transition-colors"
            @click="confirmTerms"
          >
            我已阅读并同意上述服务条款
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

// 确认同意条款
const confirmTerms = () => {
  // 存储同意状态（实际项目中可存入localStorage或后端）
  localStorage.setItem('agreedTerms', 'true')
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
    