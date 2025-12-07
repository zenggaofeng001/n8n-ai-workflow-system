
import React from 'react';

interface ChangelogItemProps {
  version: string;
  date: string;
  children: React.ReactNode;
  isLast?: boolean;
}

const ChangelogItem: React.FC<ChangelogItemProps> = ({ version, date, children, isLast }) => (
  <div className="relative pl-8">
    {!isLast && <div className="absolute left-0 top-5 h-full w-0.5 bg-gray-700"></div>}
    <div className="absolute left-[-9px] top-1 h-5 w-5 rounded-full bg-cyan-400 ring-4 ring-gray-900"></div>
    <div className="flex items-baseline">
      <h4 className="font-bold text-lg text-white">{version}</h4>
      <p className="ml-4 text-sm text-gray-500">{date}</p>
    </div>
    <div className="mt-2 text-gray-400 text-sm prose prose-sm prose-invert max-w-none prose-ul:list-disc prose-ul:pl-5">
      {children}
    </div>
  </div>
);

const Changelog: React.FC = () => {
  const today = new Date().toLocaleDateString();
  return (
    <div className="space-y-8">
      <ChangelogItem version="Version 4.1 (Final Release)" date={today}>
        <ul>
          <li><strong>Project Completion:</strong> Finalized all sections of the feasibility document, concluding the development phase.</li>
          <li><strong>UX Improvement:</strong> Implemented a dropdown menu in the navigation bar to group detailed sections, improving clarity and scalability.</li>
          <li><strong>New Section:</strong> Added this "Version History" section to document the development progress of the feasibility study.</li>
          <li><strong>Code Refactoring:</strong> Cleaned up unused components and type definitions for a more efficient codebase.</li>
        </ul>
      </ChangelogItem>
      <ChangelogItem version="Version 4.0" date="Yesterday">
        <ul>
          <li><strong>Feature Integration:</strong> Added comprehensive sections for Community Node Integration and Advanced Permissions, including security warnings and proposed MCP tools.</li>
          <li><strong>UI Polish:</strong> Highlighted the recommended Deployment Strategy to provide a clear answer to user queries.</li>
        </ul>
      </ChangelogItem>
      <ChangelogItem version="Version 3.0" date="2 days ago">
        <ul>
          <li><strong>New Core Section:</strong> Added the "Professional Opinion: Deployment Strategy" section, analyzing four different deployment models and recommending a hybrid approach.</li>
          <li><strong>Content Consolidation:</strong> Integrated various user inputs into cohesive sections like "Workflow Generation" and "Sync & Guidelines".</li>
        </ul>
      </ChangelogItem>
      <ChangelogItem version="Version 2.0" date="3 days ago">
        <ul>
          <li><strong>Major Feature:</strong> Implemented the core of the feasibility document, including Docker resource management, the MCP toolset, and the AI system prompt.</li>
          <li><strong>Architecture Definition:</strong> Detailed the component architecture and the relationship between `n8n-mcp` and `n8n-workflow`.</li>
        </ul>
      </ChangelogItem>
      <ChangelogItem version="Version 1.0" date="4 days ago" isLast={true}>
        <ul>
          <li><strong>Project Kick-off:</strong> Initialized the project structure and created the base feasibility document.</li>
          <li><strong>Core Identity:</strong> Defined the project's overview, mission, and core identity as a Gemini-driven application.</li>
        </ul>
      </ChangelogItem>
    </div>
  );
};

export default Changelog;
