import { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { Upload, FileText, ArrowRight } from 'lucide-react';

export default function Dashboard() {
  const navigate = useNavigate();
  const [jobDescription, setJobDescription] = useState('');
  const [file, setFile] = useState(null);

  const handleFileChange = (e) => {
    if (e.target.files && e.target.files[0]) {
      setFile(e.target.files[0]);
    }
  };

  const handleAnalyze = () => {
    if (file && jobDescription) {
      // Mock analyzing state then go to assistant
      navigate('/assistant');
    }
  };

  return (
    <div className="grid grid-cols-1 lg:grid-cols-2 gap-8 h-full">
      {/* Left Column - Resume Upload */}
      <div className="bg-white p-6 md:p-8 rounded-2xl shadow-sm border border-gray-100 flex flex-col">
        <div className="flex items-center gap-3 mb-6">
          <div className="p-3 bg-brand-50 text-brand-600 rounded-xl">
            <Upload size={24} />
          </div>
          <h2 className="text-2xl font-bold text-gray-900">Upload Resume</h2>
        </div>
        
        <p className="text-gray-500 mb-6">Upload your current resume in PDF format. Our AI will extract your skills, experience, and projects.</p>
        
        <div className="flex-1 flex flex-col items-center justify-center border-2 border-dashed border-gray-200 rounded-2xl bg-gray-50 hover:bg-gray-100 transition-colors p-8 relative">
          <input 
            type="file" 
            accept="application/pdf"
            onChange={handleFileChange}
            className="absolute inset-0 w-full h-full opacity-0 cursor-pointer"
          />
          <FileText size={48} className="text-gray-400 mb-4" />
          <p className="text-gray-700 font-medium mb-1">
            {file ? file.name : "Click or drag file to this area to upload"}
          </p>
          <p className="text-gray-400 text-sm">Strictly PDF files only</p>
        </div>
      </div>

      {/* Right Column - Job Description */}
      <div className="bg-white p-6 md:p-8 rounded-2xl shadow-sm border border-gray-100 flex flex-col">
        <div className="flex items-center gap-3 mb-6">
          <div className="p-3 bg-brand-50 text-brand-600 rounded-xl">
            <FileText size={24} />
          </div>
          <h2 className="text-2xl font-bold text-gray-900">Job Description</h2>
        </div>
        
        <p className="text-gray-500 mb-6">Paste the job description from LinkedIn, Naukri, or Indeed. We'll identify required keywords.</p>
        
        <textarea 
          className="flex-1 w-full p-4 border border-gray-200 rounded-xl focus:ring-2 focus:ring-brand-500 focus:border-brand-500 outline-none resize-none mb-6"
          placeholder="Paste job description here..."
          value={jobDescription}
          onChange={(e) => setJobDescription(e.target.value)}
        ></textarea>
        
        <button 
          onClick={handleAnalyze}
          disabled={!file || !jobDescription}
          className="w-full flex items-center justify-center gap-2 bg-brand-600 hover:bg-brand-700 disabled:bg-gray-300 disabled:cursor-not-allowed text-white font-semibold py-4 px-6 rounded-xl transition-colors duration-200 shadow-sm"
        >
          Start AI Analysis <ArrowRight size={20} />
        </button>
      </div>
    </div>
  );
}
