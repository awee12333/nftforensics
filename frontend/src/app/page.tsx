export default function Dashboard() {
  return (
    <div className="space-y-6">
      <header className="flex items-center justify-between">
        <h1 className="text-2xl font-bold">Forensics Dashboard</h1>
        <span className="text-sm text-slate-400">Real-time wash trade detection</span>
      </header>
      <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
        <StatCard label="Collections Tracked" value="8" color="violet" />
        <StatCard label="Wash Trades Detected" value="142" color="red" />
        <StatCard label="Suspicious Volume" value="2,847 ETH" color="amber" />
        <StatCard label="Reports Generated" value="56" color="cyan" />
      </div>
      <div className="bg-slate-900 rounded-xl border border-slate-700 p-6">
        <h2 className="text-lg font-semibold mb-4">Recent Investigations</h2>
        <div className="space-y-3">
          <InvestigationRow collection="BoredApeYachtClub" level="medium" washPct={12.4} signals={8} time="5m ago" />
          <InvestigationRow collection="CryptoPunks" level="low" washPct={3.2} signals={2} time="22m ago" />
          <InvestigationRow collection="Azuki" level="high" washPct={28.7} signals={15} time="1h ago" />
          <InvestigationRow collection="CloneX" level="medium" washPct={9.8} signals={6} time="2h ago" />
          <InvestigationRow collection="Doodles" level="clean" washPct={1.1} signals={1} time="3h ago" />
        </div>
      </div>
      <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
        <div className="bg-slate-900 rounded-xl border border-slate-700 p-6">
          <h2 className="text-lg font-semibold mb-4">Top Suspicious Wallets</h2>
          <div className="space-y-2">
            {["0x7a3f...8b2c","0x1d4e...9f3a","0x5c8b...2e7d","0x9f2a...4c1b"].map((w,i)=>(
              <div key={i} className="flex items-center justify-between p-2 rounded bg-slate-800/50">
                <span className="font-mono text-sm text-slate-300">{w}</span>
                <span className="text-xs text-red-400">{[23,18,14,11][i]} signals</span>
              </div>
            ))}
          </div>
        </div>
        <div className="bg-slate-900 rounded-xl border border-slate-700 p-6">
          <h2 className="text-lg font-semibold mb-4">Signal Types</h2>
          <div className="space-y-3">
            {[{type:"Circular Trading",count:52,pct:37},{type:"Price Manipulation",count:38,pct:27},{type:"Self Trading",count:31,pct:22},{type:"Shill Bidding",count:21,pct:15}].map(s=>(
              <div key={s.type}>
                <div className="flex justify-between text-sm mb-1">
                  <span className="text-slate-300">{s.type}</span>
                  <span className="text-slate-400">{s.count} ({s.pct}%)</span>
                </div>
                <div className="h-2 bg-slate-800 rounded-full">
                  <div className="h-2 bg-violet-500 rounded-full" style={{width:`${s.pct}%`}} />
                </div>
              </div>
            ))}
          </div>
        </div>
      </div>
    </div>
  );
}

function StatCard({label,value,color}:{label:string;value:string;color:string}) {
  const colors:Record<string,string> = {violet:"text-violet-400 border-violet-500/30",red:"text-red-400 border-red-500/30",amber:"text-amber-400 border-amber-500/30",cyan:"text-cyan-400 border-cyan-500/30"};
  return (
    <div className={`bg-slate-900 rounded-xl border ${colors[color]} p-4`}>
      <p className="text-sm text-slate-400">{label}</p>
      <p className={`text-2xl font-bold mt-1 ${colors[color].split(" ")[0]}`}>{value}</p>
    </div>
  );
}

function InvestigationRow({collection,level,washPct,signals,time}:{collection:string;level:string;washPct:number;signals:number;time:string}) {
  const colors:Record<string,string> = {high:"text-red-400 bg-red-500/20",medium:"text-amber-400 bg-amber-500/20",low:"text-emerald-400 bg-emerald-500/20",clean:"text-slate-400 bg-slate-500/20"};
  return (
    <div className="flex items-center gap-4 p-3 rounded-lg bg-slate-800/50">
      <span className="font-medium text-slate-200 w-48">{collection}</span>
      <span className={`px-2 py-0.5 rounded text-xs font-medium ${colors[level]}`}>{level.toUpperCase()}</span>
      <span className="text-sm text-slate-400 w-24">Wash: {washPct}%</span>
      <span className="text-sm text-slate-400 w-20">{signals} signals</span>
      <span className="text-xs text-slate-500 ml-auto">{time}</span>
    </div>
  );
}