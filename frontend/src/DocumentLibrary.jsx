import { useState, useEffect } from 'react'
import { Folder, Lock, FileText, Trash2, Upload, ShieldAlert, CheckCircle, Search, RefreshCw } from 'lucide-react'

export default function DocumentLibrary({ user, onUpload, isUploading }) {
  const [documents, setDocuments] = useState([])
  const [loading, setLoading] = useState(false)
  const [search, setSearch] = useState('')
  const [error, setError] = useState(null)

  const fetchDocuments = async () => {
    setLoading(true)
    setError(null)
    try {
      const res = await fetch('/api/documents')
      const data = await res.json()
      if (data.documents) {
        setDocuments(data.documents)
      } else {
        setError(data.error || 'Failed to fetch documents')
      }
    } catch (err) {
      setError('Network error fetching documents.')
    } finally {
      setLoading(false)
    }
  }

  useEffect(() => {
    if (user?.role === 'admin') {
      fetchDocuments()
    }
  }, [user])

  const handleDelete = async (filename) => {
    if (!window.confirm(`Are you sure you want to delete "${filename}"?`)) return
    try {
      const res = await fetch(`/api/documents/${encodeURIComponent(filename)}`, {
        method: 'DELETE'
      })
      const data = await res.json()
      if (data.success) {
        setDocuments(prev => prev.filter(d => d.name !== filename))
      } else {
        alert(data.error || 'Failed to delete file')
      }
    } catch (err) {
      alert('Network error deleting document')
    }
  }

  // Access check for non-admin
  if (user?.role !== 'admin') {
    return (
      <div className="flex-1 flex flex-col items-center justify-center p-8 bg-gray-50 text-center">
        <div className="w-20 h-20 bg-red-100 text-red-600 rounded-3xl flex items-center justify-center mb-6 shadow-sm">
          <Lock className="w-10 h-10" />
        </div>
        <h2 className="text-2xl font-bold text-gray-900 mb-2">Access Restricted</h2>
        <p className="text-red-600 font-semibold text-lg max-w-md bg-red-50 py-3 px-6 rounded-xl border border-red-200">
          Only Admin can access this File
        </p>
        <p className="text-sm text-gray-500 mt-4 max-w-md">
          You are currently logged in as <span className="font-semibold text-gray-700">{user?.name || 'User'}</span> ({user?.role || 'user'}). 
          Please switch to an Admin account to manage or view the document library.
        </p>
      </div>
    )
  }

  const filteredDocs = documents.filter(d => d.name.toLowerCase().includes(search.toLowerCase()))

  return (
    <div className="flex-1 flex flex-col h-full bg-white">
      {/* Header */}
      <div className="h-16 border-b border-gray-100 flex items-center justify-between px-8 bg-white shrink-0">
        <div className="flex items-center gap-3">
          <Folder className="w-6 h-6 text-brand-gold" />
          <div>
            <h2 className="text-lg font-bold text-gray-900 leading-tight">Document Library</h2>
            <p className="text-xs text-gray-500">Admin Control Panel — Knowledge Base PDFs</p>
          </div>
        </div>

        <div className="flex items-center gap-3">
          <button 
            onClick={fetchDocuments} 
            className="p-2 text-gray-400 hover:text-gray-600 rounded-lg hover:bg-gray-100 transition-colors"
            title="Refresh list"
          >
            <RefreshCw className={`w-4 h-4 ${loading ? 'animate-spin' : ''}`} />
          </button>
          
          <label className="flex items-center gap-2 px-4 py-2 bg-brand-navy text-white rounded-lg text-sm font-medium hover:bg-opacity-90 transition-colors cursor-pointer">
            <Upload className="w-4 h-4" />
            {isUploading ? "Uploading..." : "Upload New PDF"}
            <input 
              type="file" 
              accept="application/pdf"
              className="hidden"
              onChange={(e) => {
                if (e.target.files?.[0]) {
                  onUpload(e.target.files[0]).then(fetchDocuments)
                }
              }}
              disabled={isUploading}
            />
          </label>
        </div>
      </div>

      {/* Toolbar */}
      <div className="px-8 py-4 bg-gray-50/50 border-b border-gray-100 flex items-center justify-between gap-4">
        <div className="relative flex-1 max-w-md">
          <Search className="w-4 h-4 absolute left-3 top-1/2 -translate-y-1/2 text-gray-400" />
          <input 
            type="text" 
            placeholder="Search documents by name..."
            value={search}
            onChange={(e) => setSearch(e.target.value)}
            className="w-full pl-9 pr-4 py-2 bg-white border border-gray-200 rounded-lg text-sm focus:outline-none focus:ring-2 focus:ring-brand-gold/50"
          />
        </div>
        <span className="text-xs font-semibold text-gray-500 bg-white px-3 py-1.5 border border-gray-200 rounded-lg">
          Total Documents: {documents.length}
        </span>
      </div>

      {/* Content Table */}
      <div className="flex-1 overflow-y-auto p-8">
        {loading && documents.length === 0 ? (
          <div className="text-center py-20 text-gray-400">Loading documents...</div>
        ) : error ? (
          <div className="text-center py-20 text-red-500">{error}</div>
        ) : filteredDocs.length === 0 ? (
          <div className="text-center py-20 text-gray-400">
            <FileText className="w-12 h-12 mx-auto mb-3 opacity-30" />
            <p className="font-medium">No documents found.</p>
            <p className="text-xs text-gray-500 mt-1">Upload PDF files to add to the RAG knowledge base.</p>
          </div>
        ) : (
          <div className="bg-white rounded-xl border border-gray-200 shadow-sm overflow-hidden">
            <table className="w-full text-left border-collapse">
              <thead>
                <tr className="bg-gray-50 border-b border-gray-200 text-xs font-semibold text-gray-500 uppercase tracking-wider">
                  <th className="py-3 px-6">Document Name</th>
                  <th className="py-3 px-4">Size</th>
                  <th className="py-3 px-4">Status</th>
                  <th className="py-3 px-6 text-right">Actions</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-gray-100 text-sm">
                {filteredDocs.map((doc, idx) => (
                  <tr key={idx} className="hover:bg-gray-50/80 transition-colors">
                    <td className="py-4 px-6 font-medium text-gray-900 flex items-center gap-3">
                      <FileText className="w-5 h-5 text-brand-gold shrink-0" />
                      <span className="truncate max-w-md">{doc.name}</span>
                    </td>
                    <td className="py-4 px-4 text-gray-500 text-xs">{doc.size}</td>
                    <td className="py-4 px-4">
                      <span className="inline-flex items-center gap-1.5 px-2.5 py-1 rounded-full text-xs font-medium bg-green-50 text-green-700 border border-green-200">
                        <CheckCircle className="w-3 h-3" />
                        Ingested
                      </span>
                    </td>
                    <td className="py-4 px-6 text-right">
                      <button 
                        onClick={() => handleDelete(doc.name)}
                        className="text-red-500 hover:text-red-700 p-1.5 hover:bg-red-50 rounded-lg transition-colors"
                        title="Delete Document"
                      >
                        <Trash2 className="w-4 h-4" />
                      </button>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
      </div>
    </div>
  )
}
