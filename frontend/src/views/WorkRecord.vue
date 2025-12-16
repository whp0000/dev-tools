<template>
  <div class="work-record-container">
    <div class="header-row">
      <div class="top-bar">
        <el-button @click="backToTools" type="primary" plain size="small">返回工具列表</el-button>
      </div>
      <div class="calendar-header">
        <el-button @click="prevMonth" type="primary" plain size="small">&lt;</el-button>
        <h3 class="month-title">{{ currentYear }}年{{ currentMonth + 1 }}月</h3>
        <el-button @click="nextMonth" type="primary" plain size="small">&gt;</el-button>
      </div>
    </div>
    
    <div class="calendar">
      <div class="days-header">
        <div class="day-header" v-for="day in daysOfWeek" :key="day">{{ day }}</div>
      </div>
      
      <div class="record-content">
        <div
          v-for="day in calendarDays"
          :key="day.date"
          class="day-card"
          :class="{ 
            'other-month': !day.isCurrentMonth,
            'today': day.isToday 
          }"
        >
          <!-- 右上角天号浮动组件 -->
          <div class="day-number">
            {{ day.day }}
          </div>
          
          <!-- 可编辑内容区域 -->
          <div 
            class="day-content"
            :contenteditable="day.isCurrentMonth"
            :data-date="day.date"
            @blur="updateRecord($event)"
            @dblclick.stop
            @input="checkCharacterLimit($event)"
            @keydown="checkCharacterLimit($event)"
          >
            {{ getRecordContent(day.date) }}
          </div>
          <!-- 字符数提醒 -->
          <div 
            v-if="day.isCurrentMonth" 
            class="character-count"
            :class="{ 'limit-exceeded': getCharacterCount(day.date) > 1000 }"
          >
            {{ getCharacterCount(day.date) }}/1000
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import axios from 'axios'
import { useRouter } from 'vue-router'

const router = useRouter()
const currentDate = new Date()
const currentYear = ref(currentDate.getFullYear())
const currentMonth = ref(currentDate.getMonth())
const records = ref({})
const daysOfWeek = ['日', '一', '二', '三', '四', '五', '六']

// 生成日历天
const calendarDays = computed(() => {
  const days = []
  const firstDay = new Date(currentYear.value, currentMonth.value, 1)
  const lastDay = new Date(currentYear.value, currentMonth.value + 1, 0)
  const startDate = new Date(firstDay)
  startDate.setDate(startDate.getDate() - firstDay.getDay())
  // 获取今天的日期字符串，用于比较
  const todayStr = currentDate.toISOString().split('T')[0]
  
  for (let i = 0; i < 42; i++) {
    const date = new Date(startDate)
    date.setDate(startDate.getDate() + i)
    const dateStr = date.toISOString().split('T')[0]
    days.push({
      day: date.getDate(),
      date: dateStr,
      isCurrentMonth: date.getMonth() === currentMonth.value,
      isToday: dateStr === todayStr
    })
  }
  
  return days
})

// 切换到前一个月
const prevMonth = () => {
  if (currentMonth.value === 0) {
    currentMonth.value = 11
    currentYear.value--
  } else {
    currentMonth.value--
  }
  fetchAllRecordsForMonth()
}

// 切换到后一个月
const nextMonth = () => {
  if (currentMonth.value === 11) {
    currentMonth.value = 0
    currentYear.value++
  } else {
    currentMonth.value++
  }
  fetchAllRecordsForMonth()
}

// 获取特定日期的记录内容
const getRecordContent = (date) => {
  return records.value[date]?.content || ''
}

// 获取特定日期的字符数
const getCharacterCount = (date) => {
  return records.value[date]?.content?.length || 0
}

// 获取特定日期的记录
const getRecordForDate = (date) => {
  return records.value[date] || null
}

// 检查字符数限制
const checkCharacterLimit = (event) => {
  const element = event.target
  const text = element.innerText
  const MAX_LENGTH = 1000
  
  if (text.length > MAX_LENGTH) {
    // 超出限制，截断文本
    element.innerText = text.substring(0, MAX_LENGTH)
    // 显示警告
    alert('工作记录内容不能超过1000个字符')
    // 保存截断后的内容
    updateRecord(event)
  }
}

// 获取整月记录
const fetchAllRecordsForMonth = async () => {
  try {
    // 使用新的按月获取接口
    const response = await axios.get(`/api/work-records/month/${currentYear.value}/${currentMonth.value + 1}`, {
      headers: {
        Authorization: `Bearer ${localStorage.getItem('token')}`
      }
    })
    
    // 处理返回的数据，按日期存储
    const newRecords = {}
    response.data.forEach(record => {
      newRecords[record.date] = record
    })
    
    records.value = newRecords
  } catch (error) {
    console.error('Failed to fetch records for the month:', error)
    
    // 如果批量获取失败，尝试逐个获取
    // const lastDay = new Date(currentYear.value, currentMonth.value + 1, 0)
    // for (let i = 1; i <= lastDay.getDate(); i++) {
    //   const date = `${currentYear.value}-${String(currentMonth.value + 1).padStart(2, '0')}-${String(i).padStart(2, '0')}`
    //   await fetchRecord(date)
    // }
  }
}

// 获取单条记录
const fetchRecord = async (date) => {
  try {
    const response = await axios.get(`/api/work-records/${date}`, {
      headers: {
        Authorization: `Bearer ${localStorage.getItem('token')}`
      }
    })
    
    if (response.data.length > 0) {
      records.value[date] = response.data[0]
    }
  } catch (error) {
    console.error(`Failed to fetch record for ${date}:`, error)
  }
}

// 更新记录
const updateRecord = async (event) => {
  const element = event.target
  const date = element.dataset.date
  
  // 检查是否为当前月份
  const recordDate = new Date(date)
  if (recordDate.getFullYear() !== currentYear.value || recordDate.getMonth() !== currentMonth.value) {
    console.warn('Cannot update records from other months')
    return
  }
  
  const newContent = element.innerText.trim()
  const existingRecord = getRecordForDate(date)
  
  try {
    if (existingRecord) {
      // 更新现有记录
      if (newContent !== existingRecord.content) {
        const response = await axios.put(`/api/work-records/${existingRecord.id}`, {
          date: date,
          content: newContent
        }, {
          headers: {
            Authorization: `Bearer ${localStorage.getItem('token')}`
          }
        })
        records.value[date] = response.data
      }
    } else if (newContent) {
      // 添加新记录
      const response = await axios.post('/api/work-records', {
        date: date,
        content: newContent
      }, {
        headers: {
          Authorization: `Bearer ${localStorage.getItem('token')}`
        }
      })
      records.value[date] = response.data
    }
  } catch (error) {
    console.error('Failed to update record:', error)
    // 恢复原内容
    if (existingRecord) {
      element.innerText = existingRecord.content
    } else {
      element.innerText = ''
    }
  }
}

// 返回工具列表
const backToTools = () => {
  router.push('/tools')
}

onMounted(() => {
  fetchAllRecordsForMonth()
})
</script>

<style scoped>
.work-record-container {
  width: 100%;
  margin: 0;
  padding: 20px;
  background: white;
  display: flex;
  flex-direction: column;
  box-sizing: border-box;
  overflow: hidden;
  flex: 1;
}

/* 头部行布局 */
.header-row {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin: 0px;
}

.top-bar {
  flex: 0 0 auto;
}

.calendar-header {
  display: flex;
  justify-content: center;
  align-items: center;
  flex: 1;
  height: 50px;
  margin: 0;
}

.calendar-header .el-title {
  margin: 0 20px;
  font-size: 20px;
  color: #333;
}

.calendar-header .el-button {
  margin: 0 5px;
}

.calendar {
  flex: 1;
  display: flex;
  flex-direction: column;
  overflow: hidden;
}

.days-header {
  display: grid;
  grid-template-columns: repeat(7, 1fr);
  gap: 10px;
  margin-bottom: 10px;
}

.day-header {
  text-align: center;
  font-weight: 600;
  color: #666;
  padding: 10px;
}

.record-content {
  display: grid;
  grid-template-columns: repeat(7, 1fr);
  gap: 12px;
  flex: 1;
  overflow-y: auto;
  padding: 0px;
}

/* 卡片样式 */
.day-card {
  width: 100%;
  height: 150px;
  background: #f5f5f5;
  border-radius: 12px;
  padding: 0px;
  margin: 0px;
  cursor: pointer;
  transition: all 0.3s ease;
  position: relative;
  display: flex;
  flex-direction: column;
  justify-content: flex-start;
  overflow: hidden;
  box-sizing: border-box;
}

.day-card:hover {
  background: #e0e0e0;
  transform: translateY(-2px);
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
}

.day-card.other-month {
  opacity: 0.5;
}

/* 当前天的样式 */
.day-card.today {
  background-color: #e3f2fd;
  border: 2px solid #2196f3;
}

.day-card.today:hover {
  background-color: #bbdefb;
}

/* 当前天的天号样式 */
.day-card.today .day-number {
  background-color: #2196f3;
  color: white;
  box-shadow: 0 2px 8px rgba(33, 150, 243, 0.4);
}

/* 非当前月份内容不可编辑样式 */
.day-card.other-month .day-content {
  cursor: not-allowed;
  background-color: #f9f9f9;
}

/* 不可编辑内容区域样式 */
.day-content[contenteditable="false"] {
  cursor: not-allowed;
  user-select: none;
}

/* 右上角天号浮动组件 */
.day-number {
  position: absolute;
  top: 8px;
  right: 8px;
  width: 30px;
  height: 30px;
  background: #667eea;
  color: white;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 14px;
  font-weight: 600;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
  z-index: 1;
}

/* 可编辑内容区域 */
.day-content {
  margin: 0px;
  padding: 5px;
  padding-right: 35px;
  flex: 1;
  width: 100%;
  height: calc(100% - 20px);
  overflow-y: auto;
  font-size: 14px;
  line-height: 1.4;
  white-space: pre-wrap;
  word-wrap: break-word;
  text-align: left;
  outline: none;
  box-sizing: border-box;
}

/* 编辑状态样式 */
.day-content:focus {
  background: #fff9c4;
  border-radius: 8px;
  padding: 5px;
  padding-right: 40px;
}

/* 滚动条样式 */
.day-content::-webkit-scrollbar {
  width: 4px;
}

.day-content::-webkit-scrollbar-track {
  background: #f1f1f1;
  border-radius: 2px;
}

.day-content::-webkit-scrollbar-thumb {
  background: #c1c1c1;
  border-radius: 2px;
}

.day-content::-webkit-scrollbar-thumb:hover {
  background: #a1a1a1;
}

/* 字符数统计样式 */
.character-count {
  position: absolute;
  bottom: 5px;
  right: 5px;
  font-size: 11px;
  color: #888;
  background: rgba(255, 255, 255, 0.7);
  padding: 2px 5px;
  border-radius: 8px;
  z-index: 2;
  transition: all 0.3s ease;
}

/* 超出限制时的样式 */
.character-count.limit-exceeded {
  color: #ff4d4f;
  background: rgba(255, 77, 79, 0.1);
  font-weight: bold;
}

/* 编辑状态下的字符数样式 */
.day-content:focus + .character-count {
  background: rgba(255, 255, 255, 0.9);
}

/* 字符数统计的位置调整 */
.day-card {
  overflow: hidden;
}
</style>