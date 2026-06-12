"use client";

import { Activity } from "lucide-react";

type ActivityItem = {
    id: number;
    user_id: string;
    event_type: string;
    timestamp: string;
    ip_address: string;
};

export default function ActivityFeed({ activities }: { activities: ActivityItem[] }) {
    return (
        <div className="bg-white dark:bg-zinc-900 rounded-xl border border-zinc-200 dark:border-zinc-800 shadow-sm overflow-hidden h-full flex flex-col">
            <div className="p-4 border-b border-zinc-200 dark:border-zinc-800 bg-zinc-50 dark:bg-zinc-900/50 flex items-center gap-2">
                <Activity className="w-4 h-4 text-zinc-500" />
                <h3 className="font-semibold text-zinc-900 dark:text-zinc-100">Live Activity Feed</h3>
            </div>
            <div className="flex-1 overflow-y-auto p-0">
                {activities.length === 0 ? (
                    <div className="p-4 text-center text-zinc-500 text-sm">No recent activity</div>
                ) : (
                    <ul className="divide-y divide-zinc-100 dark:divide-zinc-800">
                        {activities.map((act) => (
                            <li key={act.id} className="p-3 hover:bg-zinc-50 dark:hover:bg-zinc-800/50 transition-colors text-sm">
                                <div className="flex justify-between items-start">
                                    <div className="font-medium text-blue-600 dark:text-blue-400">{act.user_id}</div>
                                    <div className="text-xs text-zinc-400">
                                        {new Date(act.timestamp).toLocaleTimeString()}
                                    </div>
                                </div>
                                <div className="mt-1 flex justify-between text-xs text-zinc-500 dark:text-zinc-400">
                                    <span className="bg-zinc-100 dark:bg-zinc-800 px-1.5 py-0.5 rounded text-zinc-700 dark:text-zinc-300">
                                        {act.event_type}
                                    </span>
                                    <span>{act.ip_address}</span>
                                </div>
                            </li>
                        ))}
                    </ul>
                )}
            </div>
        </div>
    );
}
