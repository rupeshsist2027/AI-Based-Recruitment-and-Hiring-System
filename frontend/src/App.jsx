import React, { useState, useEffect } from 'react';
import axios from 'axios';
import { Upload, FileText, CheckCircle, XCircle, HelpCircle, User, Briefcase } from 'lucide-react';

const API_BASE = 'http://127.0.0.1:8000';

function App() {
  const [jobs, setJobs] = useState([]);
  const [selectedJob, setSelectedJob] = useState(null);
  const [candidates, setCandidates] = useState([]);
  
  // Job Creation State
  const [newJob, setNewJob] = useState({ title: '', description: '', required_skills: '' });
  
  // File Upload State
  const [files, setFiles] = useState([]);
  const [uploading, setUploading] = useState(false);
  
  // Modal State
  const [selectedCandidate, setSelectedCandidate] = useState(null);
  const [interviewQuestions, setInterviewQuestions] = useState([]);
  const [loadingQuestions, setLoadingQuestions] = useState(false);

  useEffect(() => {
    fetchJobs();
  }, []);

  const fetchJobs = async () => {
    try {
      const res = await axios.get(`${API_BASE}/jobs/`);
      setJobs(res.data);
      if (res.data.length > 0 && !selectedJob) {
        setSelectedJob(res.data[0].id);
        fetchCandidates(res.data[0].id);
      }
    } catch (err) {
      console.error("Error fetching jobs", err);
    }
  };

  const fetchCandidates = async (jobId) => {
    try {
      const res = await axios.get(`${API_BASE}/candidates/${jobId}`);
      setCandidates(res.data);
    } catch (err) {
      console.error("Error fetching candidates", err);
    }
  };

  const handleCreateJob = async (e) => {
    e.preventDefault();
    try {
      await axios.post(`${API_BASE}/jobs/`, newJob);
      setNewJob({ title: '', description: '', required_skills: '' });
      fetchJobs();
    } catch (err) {
      console.error("Error creating job", err);
    }
  };

  const handleUpload = async (e) => {
    e.preventDefault();
    if (!selectedJob || files.length === 0) return;
    
    const formData = new FormData();
    formData.append('job_id', selectedJob);
    for (let i = 0; i < files.length; i++) {
        formData.append('files', files[i]);
    }

    setUploading(true);
    try {
      await axios.post(`${API_BASE}/upload-resumes/`, formData, {
        headers: {
          'Content-Type': 'multipart/form-data'
        }
      });
      alert('Resumes processed successfully!');
      fetchCandidates(selectedJob);
    } catch (err) {
      console.error("Error uploading", err);
      alert('Failed to upload resumes. Check console.');
    } finally {
      setUploading(false);
      setFiles([]);
    }
  };

  const handleGenerateQuestions = async (candidate) => {
    setSelectedCandidate(candidate);
    setLoadingQuestions(true);
    setInterviewQuestions([]);
    try {
      const res = await axios.post(`${API_BASE}/generate-interview-questions/${candidate.id}`);
      setInterviewQuestions(res.data.questions);
    } catch (err) {
      console.error("Error generating questions", err);
    } finally {
      setLoadingQuestions(false);
    }
  };

  return (
    <div className="min-h-screen bg-gray-50 text-gray-800 font-sans">
      <nav className="bg-blue-600 text-white shadow-lg p-4 font-bold text-xl flex items-center shadow-blue-500/20">
        <Briefcase className="mr-2" /> AI Recruitment & Hiring System
      </nav>

      <div className="max-w-7xl mx-auto p-4 md:p-8 grid grid-cols-1 lg:grid-cols-3 gap-8">
        
        {/* Left Sidebar */}
        <div className="space-y-8">
          {/* Create Job Form */}
          <div className="bg-white p-6 rounded-xl shadow-md border border-gray-100">
            <h2 className="text-xl font-bold mb-4 flex items-center text-gray-700">
              <FileText className="mr-2 text-blue-500" /> Create Job Description
            </h2>
            <form onSubmit={handleCreateJob} className="space-y-4">
              <div>
                <label className="block text-sm font-medium mb-1">Job Title</label>
                <input 
                  type="text" required
                  className="w-full border rounded-lg p-2 focus:ring focus:ring-blue-200 outline-none transition"
                  value={newJob.title} onChange={e => setNewJob({...newJob, title: e.target.value})} 
                  placeholder="e.g. Senior Frontend Developer"
                />
              </div>
              <div>
                <label className="block text-sm font-medium mb-1">Required Skills (Comma separated)</label>
                <input 
                  type="text" required
                  className="w-full border rounded-lg p-2 focus:ring focus:ring-blue-200 outline-none transition"
                  value={newJob.required_skills} onChange={e => setNewJob({...newJob, required_skills: e.target.value})} 
                  placeholder="React, Node.js, TypeScript"
                />
              </div>
              <div>
                <label className="block text-sm font-medium mb-1">Full Description</label>
                <textarea 
                  required rows="3"
                  className="w-full border rounded-lg p-2 focus:ring focus:ring-blue-200 outline-none transition"
                  value={newJob.description} onChange={e => setNewJob({...newJob, description: e.target.value})}
                  placeholder="We are looking for..."
                ></textarea>
              </div>
              <button type="submit" className="w-full bg-blue-600 text-white font-semibold py-2 rounded-lg hover:bg-blue-700 transition">
                Create Job
              </button>
            </form>
          </div>

          {/* Upload Resumes */}
          <div className="bg-white p-6 rounded-xl shadow-md border border-gray-100">
            <h2 className="text-xl font-bold mb-4 flex items-center text-gray-700">
              <Upload className="mr-2 text-purple-500" /> Upload Resumes
            </h2>
            <form onSubmit={handleUpload} className="space-y-4">
              <div>
                <label className="block text-sm font-medium mb-1">Select Job to Match Against</label>
                <select 
                  className="w-full border rounded-lg p-2 focus:ring focus:ring-blue-200 outline-none transition"
                  value={selectedJob || ''} 
                  onChange={e => {
                    setSelectedJob(e.target.value);
                    fetchCandidates(e.target.value);
                  }}
                >
                  <option value="" disabled>Select Job</option>
                  {jobs.map(j => <option key={j.id} value={j.id}>{j.title}</option>)}
                </select>
              </div>
              <div>
                <label className="block text-sm font-medium mb-1">Resumes (PDF / DOCX)</label>
                <input 
                  type="file" multiple accept=".pdf,.docx" required
                  className="w-full border rounded-lg p-2 file:mr-4 file:py-2 file:px-4 file:rounded-full file:border-0 file:text-sm file:font-semibold file:bg-blue-50 file:text-blue-700 hover:file:bg-blue-100"
                  onChange={e => setFiles(e.target.files)} 
                />
              </div>
              <button disabled={uploading || !selectedJob} type="submit" className="w-full bg-purple-600 text-white font-semibold py-2 rounded-lg hover:bg-purple-700 transition disabled:opacity-50">
                {uploading ? 'Processing API...' : 'Process Resumes'}
              </button>
            </form>
          </div>
        </div>

        {/* Main Dashboard - Candidates List */}
        <div className="lg:col-span-2">
          <div className="bg-white rounded-xl shadow-md border border-gray-100 overflow-hidden">
            <div className="p-6 border-b border-gray-100 bg-gray-50 flex justify-between items-center">
              <h2 className="text-xl font-bold text-gray-700 flex items-center">
                <User className="mr-2 text-green-500" /> Candidate Rankings
              </h2>
              <span className="text-sm font-medium text-gray-500">
                {candidates.length} candidates found
              </span>
            </div>
            
            {candidates.length === 0 ? (
              <div className="p-8 text-center text-gray-400">
                No candidates processed yet for the selected job. Upload resumes to see rankings.
              </div>
            ) : (
              <div className="overflow-x-auto">
                <table className="w-full text-left border-collapse">
                  <thead>
                    <tr className="bg-gray-50 text-gray-600 border-b border-gray-200">
                      <th className="p-4 font-semibold text-sm">Candidate</th>
                      <th className="p-4 font-semibold text-sm">Match %</th>
                      <th className="p-4 font-semibold text-sm">Status</th>
                      <th className="p-4 font-semibold text-sm">Actions</th>
                    </tr>
                  </thead>
                  <tbody>
                    {candidates.map((cand, idx) => (
                      <tr key={cand.id} className="border-b border-gray-100 hover:bg-gray-50 transition">
                        <td className="p-4">
                          <div className="font-semibold text-gray-800">{cand.name}</div>
                          <div className="text-xs text-gray-500">{cand.email || 'No email found'}</div>
                        </td>
                        <td className="p-4">
                          <div className="flex items-center">
                            <span className={`font-bold mr-2 ${cand.match_score >= 70 ? 'text-green-600' : cand.match_score >= 50 ? 'text-yellow-600' : 'text-red-600'}`}>
                              {cand.match_score}%
                            </span>
                            <div className="w-16 h-2 bg-gray-200 rounded-full overflow-hidden hidden md:block">
                              <div 
                                className={`h-full ${cand.match_score >= 70 ? 'bg-green-500' : cand.match_score >= 50 ? 'bg-yellow-500' : 'bg-red-500'}`} 
                                style={{width: `${cand.match_score}%`}}
                              ></div>
                            </div>
                          </div>
                        </td>
                        <td className="p-4">
                          {cand.recommendation === 'Select' && <span className="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium bg-green-100 text-green-800"><CheckCircle className="w-3 h-3 mr-1"/> Select</span>}
                          {cand.recommendation === 'Review' && <span className="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium bg-yellow-100 text-yellow-800"><HelpCircle className="w-3 h-3 mr-1"/> Review</span>}
                          {cand.recommendation === 'Reject' && <span className="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium bg-red-100 text-red-800"><XCircle className="w-3 h-3 mr-1"/> Reject</span>}
                        </td>
                        <td className="p-4">
                          <button 
                            onClick={() => handleGenerateQuestions(cand)}
                            className="text-sm font-medium text-blue-600 hover:text-blue-800 bg-blue-50 hover:bg-blue-100 px-3 py-1 rounded transition"
                          >
                            AI Interview Prep
                          </button>
                        </td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            )}
          </div>
          
          {/* Interview Prep Section */}
          {selectedCandidate && (
             <div className="mt-8 bg-white p-6 rounded-xl shadow-md border border-indigo-100">
               <h2 className="text-xl font-bold mb-4 flex items-center text-indigo-700">
                 AI Interview Generator for {selectedCandidate.name}
               </h2>
               
               <div className="mb-4 text-sm text-gray-700">
                 <p><span className="font-semibold">Missing Skills:</span> {selectedCandidate.missing_skills || 'None'}</p>
                 <p><span className="font-semibold">Matched Skills:</span> {selectedCandidate.skills || 'None'}</p>
               </div>

               {loadingQuestions ? (
                 <div className="text-center py-4 text-gray-500 animate-pulse">Generating personalized interview questions...</div>
               ) : (
                 <ul className="space-y-3">
                   {interviewQuestions.map((q, i) => (
                     <li key={i} className="bg-indigo-50 border border-indigo-100 p-3 rounded text-indigo-900 shadow-sm flex items-start">
                       <span className="bg-indigo-200 text-indigo-800 font-bold px-2 py-0.5 rounded text-xs mr-3 mt-0.5">Q{i+1}</span>
                       <span>{q}</span>
                     </li>
                   ))}
                 </ul>
               )}
             </div>
          )}

        </div>
      </div>
    </div>
  );
}

export default App;
