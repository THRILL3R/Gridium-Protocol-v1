import { type ReactNode } from 'react'
import TopNavbar from './TopNavbar'

export default function DashboardLayout({ children }: { children: ReactNode }) {
    return (
        <div className="h-full w-full bg-slate-950 text-slate-100 flex flex-col overflow-hidden">
            <TopNavbar />
            <div className="flex-1 flex overflow-hidden">
                <main className="flex-1 min-w-0 overflow-y-auto py-4 lg:py-8 w-full">
                    <div className="max-w-[1600px] mx-auto px-6 md:px-12 xl:px-24 w-full h-full">
                        {children}
                    </div>
                </main>
            </div>
        </div>
    )
}
