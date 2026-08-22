import { Scale, Plus, Search, Folder, ChevronDown, Trash2 } from 'lucide-react'

export default function Sidebar({ 
  activeView, 
  onSelectView, 
  onNewQuery, 
  recentQueries, 
  activeSessionId, 
  onSelectQuery,
  onDeleteQuery,
  user,
  onOpenProfile
}) {
  const getInitials = (name) => {
    if (!name) return 'U'
    const parts = name.trim().split(' ')
    if (parts.length >= 2) {
      return (parts[0][0] + parts[parts.length - 1][0]).toUpperCase()
    }
    return name.slice(0, 2).toUpperCase()
  }

  return (
    <div className="w-64 bg-brand-navy text-white h-full flex flex-col pt-6 pb-4 shrink-0 border-r border-gray-800">
      {/* Brand Header */}
      <div className="px-6 mb-8 flex items-center gap-3">
        <Scale className="w-8 h-8 text-brand-gold shrink-0" />
        <div>
          <h1 className="font-serif font-bold text-lg leading-tight uppercase tracking-wide">Harrison & Cole</h1>
          <p className="text-[10px] text-gray-400 tracking-widest uppercase">Attorneys at Law</p>
        </div>
      </div>

      {/* New Query Button */}
      <div className="px-4 mb-6">
        <button 
          onClick={onNewQuery}
          className="w-full bg-brand-gold/15 hover:bg-brand-gold/25 text-brand-gold border border-brand-gold/40 rounded-xl py-2.5 px-4 flex items-center justify-center gap-2 font-medium transition-all shadow-sm active:scale-95"
        >
          <Plus className="w-4 h-4" />
          New Query
        </button>
      </div>

      {/* Navigation Links */}
      <div className="flex-1 overflow-y-auto px-2 space-y-1">
        <NavItem 
          icon={Search} 
          label="Case Search" 
          active={activeView === 'chat'} 
          onClick={() => onSelectView('chat')} 
        />
        <NavItem 
          icon={Folder} 
          label="Document Library" 
          active={activeView === 'doc_library'} 
          onClick={() => onSelectView('doc_library')} 
        />

        {/* Recent Queries Header */}
        <div className="mt-8 px-4 mb-2 flex items-center justify-between">
          <p className="text-[11px] font-bold text-gray-400 uppercase tracking-wider">Recent Queries</p>
          {recentQueries.length > 0 && (
            <span className="text-[10px] bg-white/10 px-1.5 py-0.5 rounded text-gray-300">
              {recentQueries.length}
            </span>
          )}
        </div>

        {/* Dynamic Recent Queries List with Delete Option */}
        <div className="space-y-1 px-2">
          {recentQueries.length === 0 ? (
            <div className="px-3 py-4 text-center text-xs text-gray-500 rounded-lg border border-dashed border-white/10">
              No recent queries yet.
            </div>
          ) : (
            recentQueries.map((item) => (
              <div
                key={item.id}
                onClick={() => onSelectQuery(item)}
                className={`group flex items-center justify-between px-3 py-2 rounded-lg transition-all cursor-pointer ${
                  activeSessionId === item.id 
                    ? 'bg-white/15 text-white font-medium border-l-2 border-brand-gold' 
                    : 'text-gray-300 hover:bg-white/5 hover:text-white'
                }`}
              >
                <div className="flex-1 min-w-0 pr-2">
                  <p className="text-xs truncate">{item.title}</p>
                  <p className="text-[10px] text-gray-400 mt-0.5">{item.time}</p>
                </div>
                
                {/* Delete Button */}
                <button
                  onClick={(e) => {
                    e.stopPropagation()
                    onDeleteQuery(item.id)
                  }}
                  className="opacity-0 group-hover:opacity-100 p-1 text-gray-400 hover:text-red-400 hover:bg-white/10 rounded transition-all shrink-0"
                  title="Delete Conversation"
                >
                  <Trash2 className="w-3.5 h-3.5" />
                </button>
              </div>
            ))
          )}
        </div>
      </div>

      {/* Dynamic Account Profile Bottom Area */}
      <div className="px-3 pt-4 mt-auto border-t border-white/10">
        <div 
          onClick={onOpenProfile}
          className="flex items-center gap-3 hover:bg-white/10 p-2.5 rounded-xl cursor-pointer transition-all border border-transparent hover:border-white/10 group"
          title="Click to edit account / login profile"
        >
          <div className="w-9 h-9 rounded-full bg-brand-gold text-brand-navy flex items-center justify-center font-bold text-xs shrink-0 shadow-md">
            {getInitials(user?.name)}
          </div>
          
          <div className="flex-1 overflow-hidden">
            <div className="flex items-center gap-1.5">
              <p className="text-xs font-semibold truncate text-white">{user?.name || 'User Account'}</p>
              {user?.role === 'admin' ? (
                <span className="text-[9px] bg-brand-gold/20 text-brand-gold px-1.5 py-0.2 rounded font-bold uppercase">Admin</span>
              ) : (
                <span className="text-[9px] bg-blue-500/20 text-blue-300 px-1.5 py-0.2 rounded font-bold uppercase">User</span>
              )}
            </div>
            <p className="text-[11px] text-gray-400 truncate">{user?.email || 'user@gmail.com'}</p>
          </div>

          <ChevronDown className="w-4 h-4 text-gray-400 group-hover:text-white transition-colors shrink-0" />
        </div>
      </div>
    </div>
  )
}

function NavItem({ icon: Icon, label, active, onClick }) {
  return (
    <button 
      onClick={onClick}
      className={`w-full flex items-center gap-3 px-4 py-2.5 rounded-xl text-sm transition-all ${
        active 
          ? 'bg-white/10 text-white font-medium border-l-4 border-brand-gold shadow-sm' 
          : 'text-gray-400 hover:bg-white/5 hover:text-white'
      }`}
    >
      <Icon className={`w-4 h-4 ${active ? 'text-brand-gold' : ''}`} />
      {label}
    </button>
  )
}
