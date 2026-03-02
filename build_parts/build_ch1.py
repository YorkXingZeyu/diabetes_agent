# -*- coding: utf-8 -*-
"""CH1: 导论——管理者为什么必须理解AI"""

CH1 = """
<!-- ═══════════════════════ CH1 ═══════════════════════ -->
<section id="ch1">
  <div class="ch-label">Chapter 01</div>
  <h2 class="ch-title">导论：管理者为什么必须理解AI</h2>
  <p class="ch-sub">AI不再是IT部门的事。从今天起，它是每一位医疗管理者的必修课。</p>
  <div class="divider"></div>

  <!-- 1.1 -->
  <div class="section-title">1.1 管理者面临的三重困境</div>

  <p style="margin-bottom:1rem">2024年，全球医疗行业正经历一场前所未有的变革。AI技术以惊人速度渗透医疗的每一个环节——从影像诊断到药物研发，从医院运营到患者管理。作为医疗行业的管理者，你正面临三重前所未有的困境：</p>

  <div class="grid-3">
    <div class="card" style="border-top:3px solid var(--red)">
      <h3>&#x1F534; 困境一：信息不对称</h3>
      <p><strong>你的处境：</strong>AI供应商声称准确率98%、效率提升300%，但你无法判断这些数字是否可靠。你不知道应该问什么问题，不知道什么是"好"的AI产品。</p>
      <p><strong>真实案例：</strong>某三甲医院花费600万采购AI辅助诊断系统，半年后发现系统"准确率98%"是在理想实验数据上测出的，在真实临床场景下准确率仅为72%，远低于科室经验丰富的主治医师。</p>
      <p><strong>核心痛点：</strong>管理者缺乏对AI技术基本原理的理解，导致在采购、评估、验收过程中完全依赖供应商的单方面叙述。</p>
    </div>
    <div class="card" style="border-top:3px solid var(--orange)">
      <h3>&#x1F7E0; 困境二：决策复杂性爆炸</h3>
      <p><strong>你的处境：</strong>AI项目不仅涉及技术选型，还牵涉数据安全、伦理审查、科室利益、患者体验、医保合规、人员培训等多维度决策。</p>
      <p><strong>真实案例：</strong>一家综合医院引进AI分诊系统后，门诊医生强烈抵制——不是因为系统不好用，而是因为AI分诊改变了患者分流逻辑，导致部分科室门诊量下降20%，直接影响科室绩效考核。</p>
      <p><strong>核心痛点：</strong>AI项目的失败，70%不是技术原因，而是组织管理问题（麦肯锡2023年研究）。</p>
      <span class="cite">来源：McKinsey & Company, "The State of AI in 2023", McKinsey Global Survey</span>
    </div>
    <div class="card" style="border-top:3px solid var(--purple)">
      <h3>&#x1F7E3; 困境三：组织变革压力</h3>
      <p><strong>你的处境：</strong>AI不仅是一个工具升级，它正在重新定义医疗工作的流程、职责和能力要求。你需要同时管理"技术引进"和"组织转型"两条战线。</p>
      <p><strong>真实案例：</strong>北京某三甲医院放射科引进AI辅助阅片后，年轻医生反馈"AI让我成长变慢了"——过去需要独立判断200张片子才能积累的经验，现在AI直接给出结论，住院医师训练机会大幅减少。</p>
      <p><strong>核心痛点：</strong>AI在提高效率的同时，可能削弱组织的长期能力积累，管理者必须在"短期效率"和"长期能力"之间做出平衡。</p>
    </div>
  </div>

  <div class="insight">
    <p><strong>&#x1F4A1; 管理启示：</strong>这三重困境的共同根源是——管理者对AI的认知不足。本课程的目标不是把你培养成AI工程师，而是让你具备"读懂AI、评估AI、管理AI"的管理决策能力。这是AI时代医疗管理者的核心竞争力。</p>
  </div>

  <!-- 1.2 -->
  <div class="section-title">1.2 课程概览与学习路径</div>

  <p style="margin-bottom:1rem">本课程设计遵循"认知-应用-实践-展望-反思"的学习逻辑，六章内容环环相扣：</p>

  <div class="table-wrap">
    <table>
      <tr><th>章节</th><th>主题</th><th>核心问题</th><th>学习目标</th></tr>
      <tr>
        <td><strong>CH1</strong></td>
        <td>导论</td>
        <td>为什么管理者必须理解AI？</td>
        <td>建立学习动机，认识AI边界</td>
      </tr>
      <tr>
        <td><strong>CH2</strong></td>
        <td>AI认知基础</td>
        <td>AI是什么？从哪来？到哪去？</td>
        <td>理解AI发展脉络与核心技术概念</td>
      </tr>
      <tr>
        <td><strong>CH3</strong></td>
        <td>AI医疗应用全景</td>
        <td>AI在医疗的哪些场景已经落地？</td>
        <td>掌握六大应用领域的现状与潜力</td>
      </tr>
      <tr>
        <td><strong>CH4</strong></td>
        <td>糖小智案例</td>
        <td>一个AI医疗产品是怎么诞生的？</td>
        <td>通过真实案例理解AI产品全生命周期</td>
      </tr>
      <tr>
        <td><strong>CH5</strong></td>
        <td>未来发展空间</td>
        <td>AI医疗的市场有多大？机会在哪？</td>
        <td>基于咨询数据建立前瞻性判断</td>
      </tr>
      <tr>
        <td><strong>CH6</strong></td>
        <td>挑战与风险</td>
        <td>AI医疗有哪些暗礁和教训？</td>
        <td>建立风险意识与管理应对框架</td>
      </tr>
    </table>
  </div>

  <div class="learn-grid">
    <div class="lg-card know">
      <h4>&#x1F9E0; 你将知道什么（Know）</h4>
      <ul>
        <li>AI的基本原理与三次发展浪潮</li>
        <li>医疗AI六大应用场景的现状与趋势</li>
        <li>全球主要咨询机构对AI医疗的判断</li>
        <li>AI医疗的八大风险与典型失败案例</li>
        <li>中国医疗AI的监管政策框架</li>
        <li>Transformer、LLM等关键技术的管理含义</li>
      </ul>
    </div>
    <div class="lg-card skill">
      <h4>&#x1F6E0;&#xFE0F; 你能做到什么（Skill）</h4>
      <ul>
        <li>阅读并批判性评估AI产品宣传材料</li>
        <li>设计AI项目临床验证方案的基本框架</li>
        <li>用自然语言驱动AI完成简单工具开发</li>
        <li>主导AI项目的ROI分析和供应商评估</li>
        <li>识别AI产品宣传中的常见"陷阱"</li>
        <li>与技术团队高效沟通，用需求语言而非技术语言</li>
      </ul>
    </div>
    <div class="lg-card think">
      <h4>&#x1F4A1; 你的思维将如何改变（Think）</h4>
      <ul>
        <li>系统思维：看到AI对全组织的连锁效应</li>
        <li>批判性思维：不再被"准确率98%"轻易说服</li>
        <li>伦理优先：技术选型中优先考虑患者权益</li>
        <li>不确定性管理：接受AI的局限，在不确定中决策</li>
        <li>从"技术消费者"转变为"技术领导者"</li>
      </ul>
    </div>
    <div class="lg-card act">
      <h4>&#x1F3AF; 你将如何行动（Act）</h4>
      <ul>
        <li>在你的机构建立AI项目评估的标准流程</li>
        <li>用"五维决策框架"指导AI采购决策</li>
        <li>主导制定AI应用试点路线图</li>
        <li>推动建立AI治理委员会和监测机制</li>
        <li>培养团队的AI素养，而非仅采购AI工具</li>
      </ul>
    </div>
  </div>

  <!-- 1.3 -->
  <div class="section-title">1.3 正确认识AI的边界</div>

  <p style="margin-bottom:1rem">在开始学习之前，我们需要先建立一个关键认知：AI既不是万能的救世主，也不是即将取代医生的威胁。它是一种强大但有限的工具，管理者必须同时理解它的能力和局限。</p>

  <div class="two-col">
    <div>
      <h3 style="font-size:1rem;color:var(--green);margin-bottom:.8rem">&#x2705; AI在医疗中已经证明能做到的</h3>
      <ul style="font-size:.9rem;color:#444">
        <li><strong>影像筛查</strong>：肺结节、乳腺癌、眼底疾病的辅助检测已获FDA/NMPA批准，准确率在特定场景下接近甚至超过专科医生</li>
        <li><strong>文档自动化</strong>：临床笔记、出院小结的自动生成可节省医生30-50%的文书时间</li>
        <li><strong>风险预警</strong>：脓毒症、院内跌倒、再入院风险的提前预警已在多家大型医院部署</li>
        <li><strong>药物发现</strong>：AI辅助靶点筛选和分子设计已有候选药物进入临床试验阶段</li>
        <li><strong>运营优化</strong>：门诊排班、床位管理、供应链预测等运营场景效率提升显著</li>
        <li><strong>患者沟通</strong>：智能问答、健康教育、用药提醒等患者服务场景已大规模应用</li>
      </ul>
    </div>
    <div>
      <h3 style="font-size:1rem;color:var(--red);margin-bottom:.8rem">&#x274C; AI目前做不到或不该做的</h3>
      <ul style="font-size:.9rem;color:#444">
        <li><strong>独立诊断</strong>：任何AI系统都不能独立出具诊断结论，必须有执业医师审核</li>
        <li><strong>替代医生</strong>：AI缺乏真正的临床判断力、共情能力和应对罕见情况的灵活性</li>
        <li><strong>解释因果</strong>：深度学习模型通常只能发现相关性，无法解释疾病的因果机制</li>
        <li><strong>处理罕见病</strong>：训练数据不足导致AI在罕见病诊断上表现远不如专科医生</li>
        <li><strong>医疗决策</strong>：涉及患者价值观、生活质量偏好的决策，AI无法替代医患沟通</li>
        <li><strong>自我纠错</strong>：AI不知道自己"不知道"，可能在高置信度下给出完全错误的结论</li>
      </ul>
    </div>
  </div>

  <div class="note">
    <strong>&#x26A0;&#xFE0F; 关键认知：</strong> AI的核心价值不是"替代医生"，而是"扩展医生的能力边界"。最理想的模式是"AI+医生"协作——AI处理海量数据和重复性任务，医生专注于复杂判断、患者沟通和最终决策。管理者的角色是设计和优化这种协作模式。
  </div>

  <!-- 1.4 一个让你不得不重视的数字 -->
  <div class="section-title">1.4 一个让你不得不重视的数字</div>

  <div class="stat-grid">
    <div class="stat-card">
      <div class="num">$1,880亿</div>
      <div class="unit">2030年全球AI医疗市场规模</div>
      <div class="desc">PwC Health Research Institute, 2023</div>
    </div>
    <div class="stat-card" style="background:linear-gradient(135deg,#7c3aed,#4f46e5)">
      <div class="num">45%</div>
      <div class="unit">AI医疗市场年复合增长率</div>
      <div class="desc">远超医疗行业整体4%增速</div>
    </div>
    <div class="stat-card" style="background:linear-gradient(135deg,#059669,#0d9488)">
      <div class="num">130+</div>
      <div class="unit">中国NMPA已批准AI医疗产品数</div>
      <div class="desc">截至2024年底</div>
    </div>
    <div class="stat-card" style="background:linear-gradient(135deg,#d97706,#f59e0b)">
      <div class="num">2/3</div>
      <div class="unit">CEO认为AI是最重要战略议题</div>
      <div class="desc">但仅17%有系统性AI战略</div>
    </div>
    <div class="stat-card" style="background:linear-gradient(135deg,#dc2626,#f43f5e)">
      <div class="num">70%</div>
      <div class="unit">AI项目失败原因是管理问题</div>
      <div class="desc">不是技术问题 (McKinsey, 2023)</div>
    </div>
  </div>
  <span class="cite">来源：PwC Health Research Institute 2023, Gartner Hype Cycle 2024, NMPA官网, Deloitte Global Healthcare Outlook 2024, McKinsey Global Survey 2023</span>

  <div class="insight">
    <p><strong>&#x1F4A1; 关键数字背后的管理含义：</strong>AI医疗不是"要不要做"的问题，而是"怎么做好"的问题。市场在以45%的年复合增长率膨胀，但三分之二的CEO虽然认识到了AI的重要性，却只有17%有系统性战略。这意味着——大多数医疗机构还在"认知到位，行动缺位"的阶段。率先建立AI管理能力的机构，将获得巨大的先发优势。</p>
  </div>

  <!-- 1.5 -->
  <div class="section-title">1.5 AI时代管理者的角色转变</div>

  <div class="compare-box">
    <div class="compare-side old">
      <h4>&#x274C; 传统管理者角色</h4>
      <ul>
        <li>&#x1F4CB; <strong>资源调配者：</strong>人力、预算、床位分配</li>
        <li>&#x1F50D; <strong>执行监督者：</strong>确保流程执行到位</li>
        <li>&#x1F6D2; <strong>采购决策者：</strong>选择供应商、谈判价格</li>
        <li>&#x1F4C8; <strong>绩效考核者：</strong>制定KPI、评估产出</li>
      </ul>
    </div>
    <div class="compare-side new">
      <h4>&#x2705; AI时代管理者角色</h4>
      <ul>
        <li>&#x1F9E0; <strong>问题定义者：</strong>清晰定义要解决什么问题</li>
        <li>&#x1F50E; <strong>技术判断者：</strong>评估AI方案的可行性和风险</li>
        <li>&#x2696;&#xFE0F; <strong>伦理守门人：</strong>确保AI应用符合伦理和法规</li>
        <li>&#x1F91D; <strong>人机协作设计者：</strong>设计AI与医护的最优分工</li>
        <li>&#x1F4DA; <strong>组织学习推动者：</strong>培养团队AI素养和适应能力</li>
      </ul>
    </div>
  </div>

  <p style="font-size:.9rem;color:#555;margin-top:1rem">AI把"执行层"的很多工作外包给了机器——代码可以AI写，报告可以AI生成，影像可以AI分析。但"定义层"的工作不会被替代：定义什么是好的医疗服务、什么样的AI应用是安全的、如何在效率和人文之间取舍——这些问题的答案，只能来自有判断力的管理者。</p>

  <div class="case-box">
    <div class="case-title">&#x1F4CC; 引导思考：一个真实场景</div>
    <p>想象你是某市三甲医院的副院长。今天早会上，信息科主任向你汇报：市场上排名前三的AI影像公司都在报价竞标你们新院区的PACS系统AI模块。报价从200万到800万不等，每家都声称"准确率行业领先"。放射科主任态度谨慎，认为"没必要花这个钱"；院长态度积极，要求"必须紧跟潮流"。你夹在中间，需要在下周院务会上给出建议。</p>
    <p style="margin-top:.5rem"><strong>你会怎么做？</strong>带着这个问题，开始我们的学习之旅。在课程结束时，你将有一套系统框架来应对这个场景。</p>
  </div>

  <!-- Discussion A -->
  <div class="discussion">
    <div class="disc-label">&#x1F4AC; 讨论 A &middot; 热身讨论 &middot; 10分钟</div>
    <div class="disc-q">在你所在或熟悉的医疗机构中，AI目前在哪些环节已经开始使用？你对AI在医疗中的应用，最大的期待和最大的担忧分别是什么？</div>
    <div class="disc-sub">请各组分享：（1）你们机构目前用了哪些AI相关工具或系统？（2）效果如何？（3）最让你困惑的地方是什么？</div>
    <div class="disc-points">
      <span>&#x1F4CA; 已有AI应用</span>
      <span>&#x2705; 期待与收获</span>
      <span>&#x26A0;&#xFE0F; 担忧与困惑</span>
      <span>&#x2753; 最想弄清的问题</span>
    </div>
  </div>
</section>
"""

with open(r"C:\Users\ROG\diabetes_agent\build_parts\ch1.html", "w", encoding="utf-8") as f:
    f.write(CH1)
print("ch1.html OK", len(CH1.encode('utf-8')))
