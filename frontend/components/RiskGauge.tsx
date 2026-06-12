"use client";

import { PieChart, Pie, Cell, ResponsiveContainer } from "recharts";

type RiskGaugeProps = {
  score: number;
};

export default function RiskGauge({ score }: RiskGaugeProps) {
  // Determine color
  let color = "#10b981"; // Green
  if (score > 80) color = "#ef4444"; // Red
  else if (score > 40) color = "#f59e0b"; // Yellow

  const data = [
    { name: "Risk", value: score },
    { name: "Safe", value: 100 - score },
  ];

  return (
    <div className="relative h-40 w-full flex items-center justify-center">
      <ResponsiveContainer width="100%" height="100%">
        <PieChart>
          <Pie
            data={data}
            cx="50%"
            cy="50%"
            innerRadius={60}
            outerRadius={80}
            startAngle={180}
            endAngle={0}
            paddingAngle={0}
            dataKey="value"
            stroke="none"
          >
            <Cell fill={color} />
            <Cell fill="#e5e7eb" /> 
          </Pie>
        </PieChart>
      </ResponsiveContainer>
      <div className="absolute top-1/2 left-1/2 transform -translate-x-1/2 -translate-y-1/2 mt-4 text-center">
        <div className="text-3xl font-bold text-slate-800 dark:text-white">{Math.round(score)}</div>
        <div className="text-xs text-slate-500 uppercase font-semibold">Risk Score</div>
      </div>
    </div>
  );
}
