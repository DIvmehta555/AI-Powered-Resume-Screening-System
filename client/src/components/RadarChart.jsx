import { Radar } from 'react-chartjs-2'
import {
  Chart as ChartJS,
  RadialLinearScale,
  PointElement,
  LineElement,
  Filler,
  Tooltip,
  Legend,
} from 'chart.js'

ChartJS.register(RadialLinearScale, PointElement, LineElement, Filler, Tooltip, Legend)

export default function RadarChart({ data }) {
  const chartData = {
    labels: ['Skills', 'Experience', 'Education', 'Keywords', 'Formatting', 'Grammar'],
    datasets: [
      {
        label: 'Your Resume',
        data: [
          data.skill_match_percent,
          data.experience_match_percent,
          data.education_match_percent,
          data.keyword_coverage,
          data.formatting_score,
          data.score_breakdown?.grammar_score || 70,
        ],
        backgroundColor: 'rgba(59, 130, 246, 0.15)',
        borderColor: 'rgba(59, 130, 246, 0.8)',
        borderWidth: 2,
        pointBackgroundColor: '#3b82f6',
        pointBorderColor: '#fff',
        pointBorderWidth: 2,
        pointRadius: 5,
        pointHoverRadius: 7,
      },
    ],
  }

  const options = {
    responsive: true,
    maintainAspectRatio: true,
    plugins: {
      legend: { display: false },
      tooltip: {
        backgroundColor: 'rgba(17, 24, 39, 0.95)',
        borderColor: 'rgba(59, 130, 246, 0.3)',
        borderWidth: 1,
        titleColor: '#f8fafc',
        bodyColor: '#94a3b8',
        padding: 12,
        callbacks: {
          label: (ctx) => ` ${ctx.parsed.r.toFixed(1)}%`
        }
      }
    },
    scales: {
      r: {
        min: 0,
        max: 100,
        beginAtZero: true,
        grid: {
          color: 'rgba(255, 255, 255, 0.06)',
        },
        angleLines: {
          color: 'rgba(255, 255, 255, 0.06)',
        },
        pointLabels: {
          color: '#94a3b8',
          font: { size: 12, weight: '500', family: 'Inter' },
        },
        ticks: {
          display: false,
          stepSize: 25,
        },
      },
    },
  }

  return (
    <div className="radar-chart-container">
      <Radar data={chartData} options={options} />
    </div>
  )
}
