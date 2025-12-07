
import React, { useState } from 'react';

interface CodeBlockProps {
  children: React.ReactNode;
  language?: string;
}

const CodeBlock: React.FC<CodeBlockProps> = ({ children, language = 'bash' }) => {
  const [copyText, setCopyText] = useState('Copy');

  const handleCopy = () => {
    if (typeof children === 'string') {
      navigator.clipboard.writeText(children);
      setCopyText('Copied!');
      setTimeout(() => setCopyText('Copy'), 2000);
    }
  };

  return (
    <div className="bg-gray-950 rounded-lg my-4 overflow-hidden border border-gray-700 shadow-lg">
      <div className="flex justify-between items-center px-4 py-2 bg-gray-800 border-b border-gray-700">
        <span className="text-xs font-semibold text-gray-400 uppercase">{language}</span>
        <button 
          onClick={handleCopy}
          className="text-xs text-gray-400 hover:text-white transition-colors px-2 py-1 rounded-md bg-gray-700 hover:bg-gray-600"
          aria-label="Copy code"
        >
          {copyText}
        </button>
      </div>
      <pre className="p-4 text-sm overflow-x-auto">
        <code className={`language-${language} font-mono`}>
          {children}
        </code>
      </pre>
    </div>
  );
};

export default CodeBlock;
