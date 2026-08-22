import { useState, useEffect } from 'react'
import Sidebar from './Sidebar'
import ChatArea from './ChatArea'
import SourcesPanel from './SourcesPanel'
import DocumentLibrary from './DocumentLibrary'
import ProfileModal from './ProfileModal'

function App() {
  // User profile state from localStorage or default
  const [user, setUser] = useState(() => {
    const savedUser = localStorage.getItem('userProfile')
    if (savedUser) {
      try { return JSON.parse(savedUser) } catch (e) {}
    }
    return { name: 'Adv. Rahat Chowdhury', email: 'rahat.law@gmail.com', role: 'admin' }
  })
  const [isProfileOpen, setIsProfileOpen] = useState(false)

  // View state: 'chat' | 'doc_library'
  const [activeView, setActiveView] = useState('chat')

  // Chat sessions state stored in localStorage
  const [sessions, setSessions] = useState(() => {
    const saved = localStorage.getItem('legalChatSessions')
    if (saved) {
      try { return JSON.parse(saved) } catch (e) {}
    }
    return [] // Default empty (no hardcoded fake queries!)
  })

  const [currentSessionId, setCurrentSessionId] = useState(() => Date.now().toString())
  const [messages, setMessages] = useState([])
  const [sources, setSources] = useState([])
  const [isLoading, setIsLoading] = useState(false)
  const [isUploading, setIsUploading] = useState(false)

  // Save profile on change
  useEffect(() => {
    localStorage.setItem('userProfile', JSON.stringify(user))
  }, [user])

  // Save sessions on change
  useEffect(() => {
    localStorage.setItem('legalChatSessions', JSON.stringify(sessions))
  }, [sessions])

  // Helper to format timestamp
  const formatTime = () => {
    const d = new Date()
    return d.toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })
  }

  // Handle sending a message
  const handleSendMessage = async (text) => {
    const timeStr = formatTime()
    const userMsg = { role: 'user', content: text, id: Date.now(), time: timeStr }
    const updatedMessages = [...messages, userMsg]
    
    setMessages(updatedMessages)
    setIsLoading(true)
    setSources([])

    try {
      const res = await fetch('/api/chat', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ query: text })
      })
      const data = await res.json()
      
      const aiMsg = { role: 'ai', content: data.answer, id: Date.now() + 1, time: formatTime() }
      const finalMessages = [...updatedMessages, aiMsg]
      
      setMessages(finalMessages)
      const fetchedSources = data.sources || []
      setSources(fetchedSources)

      // Sync or update session in sessions list
      setSessions(prev => {
        const existingIdx = prev.findIndex(s => s.id === currentSessionId)
        const sessionTitle = text.length > 35 ? text.slice(0, 35) + '...' : text
        const updatedSession = {
          id: currentSessionId,
          title: sessionTitle,
          time: `Today, ${timeStr}`,
          messages: finalMessages,
          sources: fetchedSources
        }

        if (existingIdx >= 0) {
          const newArr = [...prev]
          newArr[existingIdx] = updatedSession
          return newArr
        } else {
          return [updatedSession, ...prev]
        }
      })

    } catch (err) {
      const errMsg = { role: 'ai', content: 'Connection Error. Please check backend connection.', id: Date.now() + 1, time: formatTime() }
      setMessages(prev => [...prev, errMsg])
    } finally {
      setIsLoading(false)
    }
  }

  // Handle Document Upload
  const handleUpload = async (file) => {
    setIsUploading(true)
    const formData = new FormData()
    formData.append('file', file)
    
    try {
      const res = await fetch('/api/upload', {
        method: 'POST',
        body: formData
      })
      const data = await res.json()
      if (data.success) {
        alert(`" ${file.name} " uploaded and processed successfully into RAG database!`)
      } else {
        alert("Upload failed: " + data.error)
      }
    } catch (err) {
      alert("Upload failed. Please check backend connection.")
    } finally {
      setIsUploading(false)
    }
  }

  // Handle New Query / New Chat Session
  const handleNewQuery = () => {
    // Generate fresh session ID
    const newId = Date.now().toString()
    setCurrentSessionId(newId)
    setMessages([])
    setSources([])
    setActiveView('chat')
  }

  // Select a past query session from recent queries
  const handleSelectQuery = (session) => {
    setCurrentSessionId(session.id)
    setMessages(session.messages || [])
    setSources(session.sources || [])
    setActiveView('chat')
  }

  // Delete a specific query session
  const handleDeleteQuery = (idToDelete) => {
    setSessions(prev => prev.filter(s => s.id !== idToDelete))
    if (currentSessionId === idToDelete) {
      handleNewQuery()
    }
  }

  return (
    <div className="flex h-screen w-screen bg-[#f1f5f9] overflow-hidden font-sans">
      {/* Sidebar */}
      <Sidebar 
        activeView={activeView}
        onSelectView={setActiveView}
        onNewQuery={handleNewQuery}
        recentQueries={sessions}
        activeSessionId={currentSessionId}
        onSelectQuery={handleSelectQuery}
        onDeleteQuery={handleDeleteQuery}
        user={user}
        onOpenProfile={() => setIsProfileOpen(true)}
      />

      {/* Main Content Area */}
      <div className="flex-1 flex h-full bg-white relative shadow-sm rounded-l-2xl z-10 overflow-hidden">
        {activeView === 'doc_library' ? (
          <DocumentLibrary 
            user={user} 
            onUpload={handleUpload} 
            isUploading={isUploading} 
          />
        ) : (
          <>
            <div className="flex-1 flex flex-col h-full">
              <ChatArea 
                messages={messages} 
                isLoading={isLoading} 
                onSendMessage={handleSendMessage} 
                onUpload={handleUpload}
                isUploading={isUploading}
                user={user}
              />
            </div>

            {/* Sources Right Sidebar */}
            <div className="w-80 bg-[#f8fafc] border-l border-gray-200 h-full flex-shrink-0 z-0">
              <SourcesPanel sources={sources} />
            </div>
          </>
        )}
      </div>

      {/* Profile / Login Modal */}
      <ProfileModal 
        isOpen={isProfileOpen}
        onClose={() => setIsProfileOpen(false)}
        user={user}
        onSave={setUser}
      />
    </div>
  )
}

export default App
