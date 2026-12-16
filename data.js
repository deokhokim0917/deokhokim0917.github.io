/* =====================================================================
   Deokho Kim · portfolio content (used by both the résumé page and the planet)
   To add an experience, copy one block in `items` and change the text.
     building: 'lab' | 'classroom' | 'workshop' | 'office' | 'pavilion'
     place:    the name on the building's sign
   New experiences get their own building on the planet automatically.
   Newest experiences show first (sorted by `start`).
   ===================================================================== */
window.DK = {
  about: {
    name: 'Deokho Kim',
    role: 'Electrical Engineering · University of Utah',
    where: 'University of Utah Asia Campus · Incheon, South Korea',
    bio: 'EE junior focused on the semiconductor industry. Undergraduate researcher, circuits TA, Lead Peer Advisor and founder of the Electronics Club. GPA 4.0. Open to semiconductor and hardware opportunities.',
    education: 'B.S. Electrical Engineering, University of Utah (Asia Campus) · GPA 4.0',
    // short chips shown on the landing page (keep them factual and short)
    highlights: ['GPA 4.0', 'Undergraduate researcher', 'Circuits TA', 'Electronics Club founder', 'Open to semiconductor & hardware roles'],
    links: [
      ['Email', 'mailto:deokho.kim03@gmail.com'],
      ['GitHub', 'https://github.com/deokhokim0917'],
      ['LinkedIn', 'https://www.linkedin.com/in/deokho-kim']
    ]
  },
  items: [
    { id: 'research', start: '2026-08', building: 'lab', place: 'Research Lab',
      title: 'Undergraduate Research Assistant', org: 'John and Marcia Price College of Engineering, University of Utah', when: 'Aug 2026 – Present',
      b: ['Brought up PDM MEMS microphones on an STM32H753ZI using hardware DFSDM/DMA for 4-channel 48 kHz/16-bit USB audio.',
          'Verified 4-channel synchronization and capture in Audacity with HPF, saturation and ring-buffer diagnostics.',
          'Modeled a tetrahedral sphere enclosure in SolidWorks, 3D-printed the parts and revised the housing after fit tests.'],
      tags: ['STM32', 'C', 'DFSDM · DMA', 'USB audio', 'SolidWorks'],
      links: [['GitHub repo', 'https://github.com/deokhokim0917/UofU-MEMS-Microphone-Research']] },

    { id: 'club', start: '2026-05', building: 'workshop', place: 'Club Workshop',
      title: 'President, Electronics Club', org: 'University of Utah Asia Campus', when: 'May 2026 – Present',
      b: ["Led the official founding of the university's Electronics Club, now 30+ members, with monthly meetings.",
          'Set up peer mentorship where upperclassmen lead juniors through 4+ hands-on builds running at the same time.'],
      tags: ['Leadership', 'Mentoring', 'Hardware builds'], links: [] },

    { id: 'ta', start: '2026-03', building: 'classroom', place: 'Circuits Classroom',
      title: 'Teaching Assistant, Circuits & Systems', org: 'University of Utah Asia Campus', when: 'Mar 2026 – Present',
      b: ['Lead hands-on lab instruction on oscilloscopes, power supplies and troubleshooting for 50+ ECE students.',
          'Work with professors to answer student technical questions and clarify theory.',
          'Restructured the lab guidelines to connect theory with practical work, which raised student satisfaction.'],
      tags: ['Teaching', 'Lab instruction', 'Circuits'], links: [] },

    { id: 'advisor', start: '2026-01', building: 'office', place: 'Advising Office',
      title: 'Lead Peer Advisor', org: 'Academic Advising Center, University of Utah Asia Campus', when: 'Jan 2026 – Present',
      b: ['Lead a team of 9 peer advisors handling high-volume communications for 100+ students.',
          'Partner with academic departments on campus-wide events like Major/Minor Day.',
          'Streamlined admin workflows and built training programs for incoming peer advisors.'],
      tags: ['Leadership', 'Advising', 'Events'], links: [] }
  ]
};
