"use client";

import { useEffect, useState } from "react";
import { Shield, Users, Zap } from "lucide-react";
import RiskGauge from "@/components/RiskGauge";
import ActivityFeed from "@/components/ActivityFeed";
import RiskyUsersTable from "@/components/RiskyUsersTable";

// API Helpers
const API_URL = "http://localhost:8000/api/v1";

interface Stats {
  total_users: number;
  high_risk_users: number;
  active_now_5m: number;
}

interface ActivityItem {
  id: number;
  user_id: string;
  event_type: string;
  timestamp: string;
  ip_address: string;
}

interface RiskyUser {
  id: string;
  username: string;
  risk_score: number;
  status: string;
}

export default function Dashboard() {
  const [stats, setStats] = useState<Stats | null>(null);
  const [activities, setActivities] = useState<ActivityItem[]>([]);
  const [riskyUsers, setRiskyUsers] = useState<RiskyUser[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchData = async () => {
      try {
        const [resStats, resActs, resUsers] = await Promise.all([
          fetch(`${API_URL}/stats`),
          fetch(`${API_URL}/activities/recent`),
          fetch(`${API_URL}/users/risk`),
        ]);

        if (resStats.ok) {
          const dStats = await resStats.json();
          setStats(dStats);
        }

        if (resActs.ok) {
          const dActs = await resActs.json();
          setActivities(Array.isArray(dActs) ? dActs : []);
        }

        if (resUsers.ok) {
          const dUsers = await resUsers.json();
          setRiskyUsers(Array.isArray(dUsers) ? dUsers : []);
        }

        setLoading(false);
      } catch (err) {
        console.error("Failed to fetch dashboard data", err);
        // Keep loading false so UI shows partial data or empty state instead of spinning forever
        setLoading(false);
      }
    };

    fetchData();
    const interval = setInterval(fetchData, 3000); // 3s polling
    return () => clearInterval(interval);
  }, []);

  if (loading) return <div className="min-h-screen flex items-center justify-center bg-zinc-950 text-zinc-400">Initializing Sentinel...</div>;

  return (
    <div className="min-h-screen bg-zinc-50 dark:bg-black text-zinc-900 dark:text-zinc-100 font-sans p-6">
      {/* Header */}
      <header className="flex items-center justify-between mb-8 max-w-7xl mx-auto">
        <div className="flex items-center gap-3">
          <div className="w-10 h-10 bg-indigo-600 rounded-lg flex items-center justify-center shadow-lg shadow-indigo-500/20">
            <Shield className="text-white w-6 h-6" />
          </div>
          <div>
            <h1 className="text-2xl font-bold tracking-tight">SENTINEL</h1>
            <div className="text-xs text-zinc-500 font-mono tracking-wider uppercase">Trust & Abuse Platform</div>
          </div>
        </div>
        <div className="flex items-center gap-4">
          <div className="flex items-center gap-2 px-3 py-1.5 bg-white dark:bg-zinc-900 border border-zinc-200 dark:border-zinc-800 rounded-md text-sm text-green-500">
            <span className="relative flex h-2 w-2">
              <span className="animate-ping absolute inline-flex h-full w-full rounded-full bg-green-400 opacity-75"></span>
              <span className="relative inline-flex rounded-full h-2 w-2 bg-green-500"></span>
            </span>
            System Operational
          </div>
          <div className="w-8 h-8 rounded-full bg-zinc-200 dark:bg-zinc-800 border border-zinc-300 dark:border-zinc-700"></div>
        </div>
      </header>

      <main className="max-w-7xl mx-auto grid grid-cols-12 gap-6">

        {/* KPI Cards */}
        <div className="col-span-12 grid grid-cols-1 md:grid-cols-3 gap-6">
          <div className="bg-white dark:bg-zinc-900 border border-zinc-200 dark:border-zinc-800 p-6 rounded-xl shadow-sm">
            <div className="flex justify-between items-start">
              <div>
                <p className="text-sm font-medium text-zinc-500">Total Users</p>
                <h3 className="text-3xl font-bold mt-2">{stats?.total_users || 0}</h3>
              </div>
              <div className="p-2 bg-zinc-100 dark:bg-zinc-800 rounded-lg">
                <Users className="w-5 h-5 text-zinc-600 dark:text-zinc-400" />
              </div>
            </div>
          </div>
          <div className="bg-white dark:bg-zinc-900 border border-zinc-200 dark:border-zinc-800 p-6 rounded-xl shadow-sm">
            <div className="flex justify-between items-start">
              <div>
                <p className="text-sm font-medium text-zinc-500">Active (5m)</p>
                <h3 className="text-3xl font-bold mt-2">{stats?.active_now_5m || 0}</h3>
              </div>
              <div className="p-2 bg-zinc-100 dark:bg-zinc-800 rounded-lg">
                <Zap className="w-5 h-5 text-blue-500" />
              </div>
            </div>
          </div>
          <div className="bg-white dark:bg-zinc-900 border border-red-100 dark:border-red-900/30 p-6 rounded-xl shadow-sm">
            <div className="flex justify-between items-start">
              <div>
                <p className="text-sm font-medium text-zinc-500">High Risk Users</p>
                <h3 className="text-3xl font-bold mt-2 text-red-600">{stats?.high_risk_users || 0}</h3>
              </div>
              <div className="p-2 bg-red-50 dark:bg-red-900/20 rounded-lg">
                <Shield className="w-5 h-5 text-red-500" />
              </div>
            </div>
          </div>
        </div>

        {/* Main Content Area */}
        <div className="col-span-12 lg:col-span-8 h-[600px]">
          <RiskyUsersTable users={riskyUsers} />
        </div>

        {/* Sidebar */}
        <div className="col-span-12 lg:col-span-4 h-[600px] flex flex-col gap-6">
          <div className="flex-1">
            <ActivityFeed activities={activities} />
          </div>
          <div className="h-64 bg-white dark:bg-zinc-900 rounded-xl border border-zinc-200 dark:border-zinc-800 shadow-sm p-4 flex flex-col items-center justify-center">
            <h4 className="text-sm font-medium text-zinc-500 mb-2 w-full text-left">Platform Health</h4>
            {/* Reusing Risk Gauge for system load or health as placeholder */}
            <RiskGauge score={Math.min(100, (stats?.active_now_5m || 0) * 2)} />
            <p className="text-xs text-zinc-400 mt-2">Current Load Index</p>
          </div>
        </div>

      </main>
    </div>
  );
}
