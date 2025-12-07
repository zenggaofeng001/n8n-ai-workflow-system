
import React from 'react';

interface SectionProps {
  title: string;
  icon: React.ReactNode;
  children: React.ReactNode;
  id: string;
}

const Section: React.FC<SectionProps> = ({ title, icon, children, id }) => {
  return (
    <section id={id} className="mb-16 scroll-mt-20">
      <div className="flex items-center mb-6">
        <div className="bg-gray-800 p-3 rounded-lg mr-4 border border-gray-700">
          {icon}
        </div>
        <h2 className="text-2xl md:text-3xl font-bold text-cyan-400">{title}</h2>
      </div>
      <div className="prose prose-invert max-w-none text-gray-300 prose-p:leading-relaxed prose-headings:text-gray-100 prose-strong:text-gray-100 prose-a:text-teal-400 hover:prose-a:text-teal-300 prose-li:marker:text-cyan-400">
        {children}
      </div>
    </section>
  );
};

export default Section;
