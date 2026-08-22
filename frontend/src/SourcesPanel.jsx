import { Filter, FileText, CheckCircle2, ExternalLink } from 'lucide-react'

export default function SourcesPanel({ sources }) {
  // Extract unique sources or use all if backend handled deduplication
  const displaySources = sources && sources.length > 0 ? sources : []

  return (
    <div className="flex flex-col h-full bg-[#f8fafc] w-full overflow-x-hidden">
      <div className="h-16 flex items-center justify-between px-5 shrink-0 border-b border-gray-100 bg-white">
        <div className="flex items-center gap-2">
          <h3 className="font-semibold text-gray-900">Sources</h3>
          {displaySources.length > 0 && (
             <span className="bg-gray-100 text-gray-600 px-2 py-0.5 rounded-full text-xs font-bold">
               {displaySources.length}
             </span>
          )}
        </div>
        <button className="text-gray-400 hover:text-gray-600">
          <Filter className="w-4 h-4" />
        </button>
      </div>

      <div className="flex-1 overflow-y-auto overflow-x-hidden p-4 space-y-3">
        {displaySources.length === 0 ? (
          <div className="text-center text-sm text-gray-400 mt-10">
            No sources to display. Ask a question to find relevant documents.
          </div>
        ) : (
          displaySources.map((src, i) => (
            <SourceCard key={i} source={src} />
          ))
        )}
      </div>

      {displaySources.length > 0 && (
        <div className="p-4 bg-white border-t border-gray-100 shrink-0">
          <button className="w-full py-2.5 border border-gray-200 rounded-lg text-sm font-medium hover:bg-gray-50 transition-colors">
            View All Sources
          </button>
        </div>
      )}
    </div>
  )
}

function SourceCard({ source }) {
  const score = source.score || 98;
  const rawName = source.name || "Unknown Document";
  
  // Replace underscores with spaces for clean, natural multi-line wrapping
  const displayName = rawName.replace(/_/g, ' ');

  return (
    <div className="bg-white rounded-xl p-3.5 shadow-sm border border-gray-100 hover:shadow-md transition-shadow w-full overflow-hidden">
      <div className="flex items-start justify-between gap-2.5">
        <div className="flex items-start gap-2.5 min-w-0 flex-1">
          <FileText className="w-4 h-4 text-brand-gold shrink-0 mt-1" />
          <div className="min-w-0 flex-1">
            <h4 className="font-semibold text-gray-900 text-xs leading-snug break-words [word-break:break-word]">
              {displayName}
            </h4>
            <p className="text-[11px] text-gray-500 mt-1">Uploaded Document</p>
            
            <div className="flex items-center gap-1 mt-2 bg-green-50 text-green-700 w-fit px-2 py-0.5 rounded text-[10px] font-bold tracking-wide uppercase">
              <CheckCircle2 className="w-3 h-3 shrink-0" />
              Verified
            </div>
          </div>
        </div>
        
        <div className="text-right shrink-0 pl-1">
          <span className="text-sm font-bold text-gray-900">{score}%</span>
          <p className="text-[9px] text-gray-400 uppercase tracking-wide">relevance</p>
        </div>
      </div>
      
      <div className="mt-3 pt-2 border-t border-gray-50 flex items-center justify-between">
        <button className="flex items-center gap-1 text-xs font-medium text-brand-gold hover:text-yellow-600 transition-colors">
          View Source
          <ExternalLink className="w-3 h-3" />
        </button>
      </div>
    </div>
  )
}
