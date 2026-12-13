(function () {
  var style = getComputedStyle(document.documentElement);
  var accent = style.getPropertyValue('--accent').trim();
  var accent2 = style.getPropertyValue('--accent2').trim();
  var ink = style.getPropertyValue('--ink').trim();
  var muted = style.getPropertyValue('--muted').trim();
  var rule = style.getPropertyValue('--rule').trim();
  var bg2 = style.getPropertyValue('--bg2').trim();

  var dates = ['11-30', '12-02', '12-04', '12-05', '12-06', '12-07', '12-08', '12-09', '12-10', '12-11', '12-12', '12-13'];
  var open = [3799, 2705, 3008, 3008, 3008, 3031, 3033, 3546, 3562, 3537, 3775, 3923];
  var area = [131, 102, 114, 114, 114, 116, 116, 126, 126, 126, 128, 133];

  var baseTooltip = { trigger: 'axis', appendToBody: true };
  var baseGrid = { left: 48, right: 56, top: 40, bottom: 32 };

  // ---- 图 1：待证目标数 + area 数（双轴折线） ----
  var c1 = echarts.init(document.getElementById('chart-targets'), null, { renderer: 'svg' });
  c1.setOption({
    animation: false,
    tooltip: baseTooltip,
    legend: { data: ['待证目标 [ ]', 'area 数'], top: 8, textStyle: { color: muted } },
    grid: baseGrid,
    xAxis: {
      type: 'category',
      data: dates,
      axisLine: { lineStyle: { color: rule } },
      axisLabel: { color: muted },
      axisTick: { show: false }
    },
    yAxis: [
      {
        type: 'value',
        name: '待证目标数',
        nameTextStyle: { color: muted },
        axisLine: { show: false },
        axisLabel: { color: muted },
        splitLine: { lineStyle: { color: rule } }
      },
      {
        type: 'value',
        name: 'area 数',
        nameTextStyle: { color: muted },
        axisLine: { show: false },
        axisLabel: { color: muted },
        splitLine: { show: false }
      }
    ],
    series: [
      {
        name: '待证目标 [ ]',
        type: 'line',
        data: open,
        smooth: false,
        symbol: 'circle',
        symbolSize: 7,
        lineStyle: { color: accent, width: 2.5 },
        itemStyle: { color: accent },
        areaStyle: { color: accent + '14' }
      },
      {
        name: 'area 数',
        type: 'line',
        yAxisIndex: 1,
        data: area,
        smooth: false,
        symbol: 'diamond',
        symbolSize: 7,
        lineStyle: { color: accent2, width: 2, type: 'dashed' },
        itemStyle: { color: accent2 }
      }
    ]
  });
  window.addEventListener('resize', function () { c1.resize(); });

  // ---- 图 2：PROGRESS 累计段数 ----
  var pdates = ['11-29', '11-30', '12-05', '12-06', '12-07', '12-08', '12-09', '12-10', '12-11', '12-12', '12-13'];
  var pcount = [1, 2, 5, 5, 7, 11, 12, 14, 18, 20, 22];

  var c2 = echarts.init(document.getElementById('chart-progress'), null, { renderer: 'svg' });
  c2.setOption({
    animation: false,
    tooltip: baseTooltip,
    grid: { left: 48, right: 32, top: 40, bottom: 32 },
    xAxis: {
      type: 'category',
      data: pdates,
      boundaryGap: false,
      axisLine: { lineStyle: { color: rule } },
      axisLabel: { color: muted },
      axisTick: { show: false }
    },
    yAxis: {
      type: 'value',
      name: '累计段数',
      nameTextStyle: { color: muted },
      axisLine: { show: false },
      axisLabel: { color: muted },
      splitLine: { lineStyle: { color: rule } },
      minInterval: 1
    },
    series: [
      {
        name: 'PROGRESS 累计段数',
        type: 'line',
        data: pcount,
        smooth: false,
        symbol: 'circle',
        symbolSize: 8,
        lineStyle: { color: accent, width: 2.5 },
        itemStyle: { color: accent },
        areaStyle: { color: accent + '1c' }
      }
    ]
  });
  window.addEventListener('resize', function () { c2.resize(); });
})();
