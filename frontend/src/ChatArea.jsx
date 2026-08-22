import { useState, useRef, useEffect } from 'react'
import { Upload, Bell, Search, Command, Send, Copy, Share2, Quote, ThumbsUp, ThumbsDown, Scale, Check } from 'lucide-react'
import ReactMarkdown from 'react-markdown'

export default function ChatArea({ messages, isLoading, onSendMessage, onUpload, isUploading, user }) {
  const [input, setInput] = useState('')
  const [copiedId, setCopiedId] = useState(null)
  const fileInputRef = useRef(null)
  const messagesEndRef = useRef(null)

  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: "smooth" })
  }, [messages, isLoading])

  const handleSubmit = (e) => {
    e.preventDefault()
    if (!input.trim() || isLoading) return
    onSendMessage(input)
    setInput('')
  }

  const handleCopy = (content, id) => {
    navigator.clipboard.writeText(content)
    setCopiedId(id)
    setTimeout(() => setCopiedId(null), 2000)
  }

  const getUserInitials = (name) => {
    if (!name) return 'U'
    const parts = name.trim().split(' ')
    if (parts.length >= 2) {
      return (parts[0][0] + parts[parts.length - 1][0]).toUpperCase()
    }
    return name.slice(0, 2).toUpperCase()
  }

  return (
    <div className="flex flex-col h-full relative bg-white">
      {/* Top Header */}
      <div className="h-16 border-b border-gray-100 flex items-center justify-between px-6 bg-white shrink-0 rounded-tl-2xl">
        <div className="flex-1 max-w-xl relative">
          <Search className="w-4 h-4 absolute left-3 top-1/2 -translate-y-1/2 text-gray-400" />
          <input 
            type="text" 
            placeholder="Search cases, statutes, documents..." 
            className="w-full bg-gray-50 border border-gray-200 rounded-lg pl-9 pr-12 py-2 text-sm focus:outline-none focus:ring-2 focus:ring-brand-gold/50"
          />
          <div className="absolute right-3 top-1/2 -translate-y-1/2 flex items-center gap-1 text-gray-400">
            <Command className="w-3 h-3" />
            <span className="text-xs font-medium">K</span>
          </div>
        </div>
        
        <div className="flex items-center gap-4">
          <input 
            type="file" 
            className="hidden" 
            ref={fileInputRef} 
            accept="application/pdf"
            onChange={(e) => e.target.files?.[0] && onUpload(e.target.files[0])}
          />
          <button 
            onClick={() => fileInputRef.current?.click()}
            disabled={isUploading}
            className="flex items-center gap-2 px-4 py-2 border border-gray-200 rounded-lg text-sm font-medium hover:bg-gray-50 transition-colors disabled:opacity-50"
          >
            <Upload className="w-4 h-4 text-brand-gold" />
            {isUploading ? "Uploading..." : "Upload Document"}
          </button>
          <button className="w-9 h-9 flex items-center justify-center rounded-full hover:bg-gray-100 text-gray-500">
            <Bell className="w-5 h-5" />
          </button>
        </div>
      </div>

      {/* Main Chat Content */}
      <div className="flex-1 overflow-y-auto px-8 py-6 pb-36">
        <div className="max-w-4xl mx-auto space-y-8">
          
          <div className="flex items-center gap-3 mb-8">
            <div className="w-10 h-10 rounded-xl bg-brand-gold/10 flex items-center justify-center shadow-sm border border-brand-gold/20">
              <Scale className="w-6 h-6 text-brand-gold" />
            </div>
            <div>
              <h2 className="text-lg font-bold text-gray-900">Legal AI Assistant</h2>
              <p className="text-sm text-gray-500">Your AI-powered legal research partner</p>
            </div>
          </div>

          {messages.length === 0 && !isLoading && (
             <div className="text-center text-gray-400 mt-20">
               <Scale className="w-16 h-16 mx-auto mb-4 opacity-20 text-brand-gold" />
               <p className="font-medium text-gray-600">Ask a question or upload a document to begin.</p>
               <p className="text-xs text-gray-400 mt-1">Get precise answers backed by indexed legal sources.</p>
             </div>
          )}

          {messages.map((msg) => (
            <div key={msg.id} className="flex gap-4">
              <div className="shrink-0 mt-1">
                {msg.role === 'user' ? (
                  <div className="w-8 h-8 rounded-full bg-brand-navy flex items-center justify-center text-brand-gold text-xs font-bold shadow-sm">
                    {getUserInitials(user?.name)}
                  </div>
                ) : (
                  <div className="w-8 h-8 rounded-full bg-brand-gold/20 flex items-center justify-center border border-brand-gold/30">
                    <Scale className="w-4 h-4 text-brand-gold" />
                  </div>
                )}
              </div>
              
              <div className="flex-1 max-w-3xl">
                <div className="flex items-center justify-between mb-1.5">
                  <span className="font-semibold text-gray-900 text-sm">{msg.role === 'user' ? (user?.name || 'You') : 'Legal AI Assistant'}</span>
                  <span className="text-[11px] text-gray-400">{msg.time || 'Just now'}</span>
                </div>
                
                <div className={`prose prose-sm max-w-none ${
                  msg.role === 'user' 
                    ? 'text-gray-800 bg-gray-50 p-4 rounded-2xl rounded-tl-none border border-gray-100 shadow-sm' 
                    : 'text-gray-800 bg-white p-5 rounded-2xl border border-gray-100 shadow-sm'
                }`}>
                  <ReactMarkdown
                    components={{
                      h2: ({ children }) => {
                        const text = String(children)
                        if (text.includes("Confidence Level")) {
                          return (
                            <div className="my-4 p-3 rounded-xl bg-gray-50 border border-gray-200 flex items-center gap-2 text-xs font-bold text-gray-900 shadow-2xs">
                              <span>{children}</span>
                            </div>
                          )
                        }
                        return (
                          <div className="mt-5 mb-2 font-bold text-xs text-brand-navy flex items-center gap-2 border-b border-brand-gold/30 pb-1.5 uppercase tracking-wider">
                            <span>{children}</span>
                          </div>
                        )
                      },
                      p: ({ children }) => <p className="text-sm text-gray-700 leading-relaxed mb-3">{children}</p>,
                      li: ({ children }) => <li className="text-sm text-gray-700 leading-relaxed mb-1">{children}</li>,
                      code: ({ children }) => <code className="bg-gray-100 text-brand-navy px-1.5 py-0.5 rounded text-xs font-mono">{children}</code>
                    }}
                  >
                    {msg.content}
                  </ReactMarkdown>
                </div>

                {msg.role === 'ai' && (
                  <div className="flex items-center justify-between mt-4 pt-4 border-t border-gray-100">
                    <div className="flex items-center gap-2">
                      <ActionButton 
                        icon={copiedId === msg.id ? Check : Copy} 
                        label={copiedId === msg.id ? "Copied!" : "Copy"} 
                        onClick={() => handleCopy(msg.content, msg.id)} 
                      />
                      <ActionButton 
                        icon={Share2} 
                        label="Share" 
                        onClick={() => {
                          if (navigator.share) {
                            navigator.share({ title: 'Legal AI Answer', text: msg.content })
                          } else {
                            handleCopy(msg.content, msg.id)
                          }
                        }}
                      />
                      <ActionButton icon={Quote} label="Citations Included" />
                    </div>
                    <div className="flex items-center gap-3">
                      <span className="text-xs text-gray-400">Was this helpful?</span>
                      <button className="text-gray-400 hover:text-green-600 transition-colors"><ThumbsUp className="w-4 h-4" /></button>
                      <button className="text-gray-400 hover:text-red-600 transition-colors"><ThumbsDown className="w-4 h-4" /></button>
                    </div>
                  </div>
                )}
              </div>
            </div>
          ))}

          {isLoading && (
            <div className="flex gap-4">
               <div className="shrink-0 mt-1">
                  <div className="w-8 h-8 rounded-full bg-brand-gold/20 flex items-center justify-center">
                    <Scale className="w-4 h-4 text-brand-gold animate-pulse" />
                  </div>
              </div>
              <div className="flex-1 flex items-center">
                 <div className="flex gap-1.5 p-3 bg-gray-50 rounded-2xl border border-gray-100">
                    <div className="w-2 h-2 rounded-full bg-brand-gold animate-bounce"></div>
                    <div className="w-2 h-2 rounded-full bg-brand-gold animate-bounce" style={{animationDelay: '0.2s'}}></div>
                    <div className="w-2 h-2 rounded-full bg-brand-gold animate-bounce" style={{animationDelay: '0.4s'}}></div>
                 </div>
              </div>
            </div>
          )}
          <div ref={messagesEndRef} />
        </div>
      </div>

      {/* Input Area */}
      <div className="absolute bottom-0 left-0 right-0 bg-gradient-to-t from-white via-white to-transparent pt-8 pb-6 px-8">
        <div className="max-w-4xl mx-auto">
          <form onSubmit={handleSubmit} className="relative shadow-lg rounded-2xl bg-white border border-gray-200 focus-within:ring-2 focus-within:ring-brand-gold/50 focus-within:border-transparent transition-all">
            <input 
              type="text"
              value={input}
              onChange={(e) => setInput(e.target.value)}
              placeholder="Ask a legal question or search precedents..."
              className="w-full py-4 pl-4 pr-12 rounded-2xl focus:outline-none text-sm text-gray-800 placeholder-gray-400"
              disabled={isLoading}
            />
            <button 
              type="submit" 
              disabled={isLoading || !input.trim()}
              className="absolute right-3 top-1/2 -translate-y-1/2 w-8 h-8 flex items-center justify-center rounded-xl bg-brand-navy hover:bg-opacity-90 text-white transition-colors disabled:opacity-40"
            >
              <Send className="w-4 h-4 ml-0.5" />
            </button>
          </form>
          <p className="text-center text-[10px] text-gray-400 mt-2">Legal AI can make mistakes. Verify important legal information.</p>
        </div>
      </div>
    </div>
  )
}

function ActionButton({ icon: Icon, label, onClick }) {
  return (
    <button onClick={onClick} className="flex items-center gap-1.5 px-3 py-1.5 rounded-lg border border-gray-200 text-xs font-medium text-gray-600 hover:bg-gray-50 transition-colors">
      <Icon className="w-3.5 h-3.5 text-brand-gold" />
      {label}
    </button>
  )
}
