import { useState } from 'react'
import { X, User, Mail, Shield, Check } from 'lucide-react'

export default function ProfileModal({ isOpen, onClose, user, onSave }) {
  const [name, setName] = useState(user?.name || '')
  const [email, setEmail] = useState(user?.email || '')
  const [role, setRole] = useState(user?.role || 'admin')

  if (!isOpen) return null

  const handleSubmit = (e) => {
    e.preventDefault()
    if (!name.trim() || !email.trim()) return
    onSave({
      name: name.trim(),
      email: email.trim(),
      role: role
    })
    onClose()
  }

  return (
    <div className="fixed inset-0 z-50 bg-black/50 backdrop-blur-sm flex items-center justify-center p-4">
      <div className="bg-white rounded-2xl shadow-xl w-full max-w-md overflow-hidden border border-gray-100 animate-in fade-in zoom-in duration-200">
        
        {/* Header */}
        <div className="bg-brand-navy text-white px-6 py-4 flex items-center justify-between">
          <div className="flex items-center gap-2">
            <User className="w-5 h-5 text-brand-gold" />
            <h3 className="font-bold text-lg">Account & Profile Settings</h3>
          </div>
          <button 
            onClick={onClose} 
            className="text-gray-400 hover:text-white p-1 rounded-lg hover:bg-white/10 transition-colors"
          >
            <X className="w-5 h-5" />
          </button>
        </div>

        {/* Form */}
        <form onSubmit={handleSubmit} className="p-6 space-y-4">
          <div>
            <label className="block text-xs font-bold text-gray-700 uppercase tracking-wider mb-1.5">
              Full Name
            </label>
            <div className="relative">
              <User className="w-4 h-4 absolute left-3 top-1/2 -translate-y-1/2 text-gray-400" />
              <input 
                type="text" 
                required
                value={name}
                onChange={(e) => setName(e.target.value)}
                placeholder="e.g. Adv. Rahat Chowdhury"
                className="w-full pl-9 pr-4 py-2.5 bg-gray-50 border border-gray-200 rounded-xl text-sm focus:outline-none focus:ring-2 focus:ring-brand-gold/50"
              />
            </div>
          </div>

          <div>
            <label className="block text-xs font-bold text-gray-700 uppercase tracking-wider mb-1.5">
              Gmail / Email Address
            </label>
            <div className="relative">
              <Mail className="w-4 h-4 absolute left-3 top-1/2 -translate-y-1/2 text-gray-400" />
              <input 
                type="email" 
                required
                value={email}
                onChange={(e) => setEmail(e.target.value)}
                placeholder="e.g. rahat.law@gmail.com"
                className="w-full pl-9 pr-4 py-2.5 bg-gray-50 border border-gray-200 rounded-xl text-sm focus:outline-none focus:ring-2 focus:ring-brand-gold/50"
              />
            </div>
          </div>

          <div>
            <label className="block text-xs font-bold text-gray-700 uppercase tracking-wider mb-1.5">
              Account Role (Permissions)
            </label>
            <div className="grid grid-cols-2 gap-3">
              <button
                type="button"
                onClick={() => setRole('admin')}
                className={`py-3 px-4 rounded-xl border flex flex-col items-center gap-1 transition-all ${
                  role === 'admin' 
                    ? 'border-brand-gold bg-brand-gold/10 text-brand-navy font-bold shadow-sm' 
                    : 'border-gray-200 text-gray-600 hover:bg-gray-50'
                }`}
              >
                <div className="flex items-center gap-1.5 text-xs">
                  <Shield className="w-4 h-4 text-brand-gold" />
                  <span>Admin</span>
                </div>
                <span className="text-[10px] text-gray-500 font-normal">Full Access & Doc Library</span>
              </button>

              <button
                type="button"
                onClick={() => setRole('user')}
                className={`py-3 px-4 rounded-xl border flex flex-col items-center gap-1 transition-all ${
                  role === 'user' 
                    ? 'border-blue-500 bg-blue-50 text-blue-900 font-bold shadow-sm' 
                    : 'border-gray-200 text-gray-600 hover:bg-gray-50'
                }`}
              >
                <div className="flex items-center gap-1.5 text-xs">
                  <User className="w-4 h-4 text-blue-500" />
                  <span>User / Client</span>
                </div>
                <span className="text-[10px] text-gray-500 font-normal">Restricted Access</span>
              </button>
            </div>
          </div>

          <div className="pt-4 flex items-center justify-end gap-3">
            <button
              type="button"
              onClick={onClose}
              className="px-4 py-2 text-sm font-medium text-gray-600 hover:bg-gray-100 rounded-xl transition-colors"
            >
              Cancel
            </button>
            <button
              type="submit"
              className="flex items-center gap-2 px-5 py-2 text-sm font-semibold text-white bg-brand-navy rounded-xl hover:bg-opacity-90 transition-colors shadow-sm"
            >
              <Check className="w-4 h-4 text-brand-gold" />
              Save Account Profile
            </button>
          </div>
        </form>
      </div>
    </div>
  )
}
