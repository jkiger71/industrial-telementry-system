<template>
  <div class="chart-container">
    <v-chart 
      ref="chartRef"
      class="chart" 
      :option="chartOption" 
      autocall="true" 
      @datazoom="handleUserZoom"
    />
  </div>
</template>

<script setup>
import { ref, watch } from 'vue';
import { use } from 'echarts/core';
import { CanvasRenderer } from 'echarts/renderers';
import { ScatterChart } from 'echarts/charts';
import {
  TitleComponent,
  TooltipComponent,
  GridComponent,
  DataZoomComponent
} from 'echarts/components';
import VChart from 'vue-echarts';

use([
  CanvasRenderer,
  ScatterChart,
  TitleComponent,
  TooltipComponent,
  GridComponent,
  DataZoomComponent
]);

// 1. Define Props to accept live streaming data from the parent
const props = defineProps({
  chartData: {
    type: Array,
    required: true,
    default: () => []
  },
  titleText: {
    type: String,
    default: 'Live Streaming Scatter Plot'
  }
});

const chartRef = ref(null);
const isUserZoomed = ref(false);
const zoomWindow = ref({ xStart: 0, xEnd: 100, yStart: 0, yEnd: 100 });

const chartOption = ref({
  title: { text: props.titleText, left: 'center' },
  tooltip: {
    trigger: 'item',
    formatter: (params) => `X: ${params.value[0].toFixed(2)}<br/>Y: ${params.value[1].toFixed(2)}`
  },
  grid: { bottom: 80, right: 80 },
  xAxis: { type: 'value', splitLine: { show: true } },
  yAxis: { type: 'value', splitLine: { show: true } },
  dataZoom: [
    { type: 'slider', show: true, xAxisIndex: 0, start: 0, end: 100, bottom: 20 },
    { type: 'slider', show: true, yAxisIndex: 0, start: 0, end: 100, right: 20 },
    { type: 'inside', xAxisIndex: 0, start: 0, end: 100 },
    { type: 'inside', yAxisIndex: 0, start: 0, end: 100 }
  ],
  series: [
    {
      name: 'Streaming Data',
      type: 'scatter',
      symbolSize: 10,
      data: props.chartData // Initialize with prop data
    }
  ]
});

// 2. Intercept zoom changes so streaming doesn't break user view
const handleUserZoom = (event) => {
  let xStart = 0, xEnd = 100, yStart = 0, yEnd = 100;

  if (event.batch) {
    xStart = event.batch[0]?.start ?? zoomWindow.value.xStart;
    xEnd = event.batch[0]?.end ?? zoomWindow.value.xEnd;
    yStart = event.batch[1]?.start ?? zoomWindow.value.yStart;
    yEnd = event.batch[1]?.end ?? zoomWindow.value.yEnd;
  } else {
    xStart = event.start ?? zoomWindow.value.xStart;
    xEnd = event.end ?? zoomWindow.value.xEnd;
    if (event.dataZoomId && event.dataZoomId.includes('1')) {
      yStart = event.start;
      yEnd = event.end;
    }
  }

  zoomWindow.value = { xStart, xEnd, yStart, yEnd };
  isUserZoomed.value = (xStart > 0 || xEnd < 100 || yStart > 0 || yEnd < 100);
};

// 3. Watch for parent data updates and use setOption for high-performance canvas updates
watch(() => props.chartData, (newData) => {
  if (!chartRef.value) return;

  const updatedOptions = {
    series: [{ data: newData }]
  };

  // Keep the zoom persistent if the user is looking closely at something
  if (isUserZoomed.value) {
    updatedOptions.dataZoom = [
      { xAxisIndex: 0, start: zoomWindow.value.xStart, end: zoomWindow.value.xEnd },
      { yAxisIndex: 0, start: zoomWindow.value.yStart, end: zoomWindow.value.yEnd }
    ];
  }

  chartRef.value.setOption(updatedOptions);
}, { deep: true }); // deep: true is required to watch array push operations
</script>

<style scoped>
.chart-container { width: 100%; display: flex; justify-content: center; }
.chart { width: 100%; max-width: 900px; height: 600px; }
</style>
