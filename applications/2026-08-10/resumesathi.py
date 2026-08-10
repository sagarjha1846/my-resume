"""Tailored resume + cover letter for ResumeSathi.com - Frontend Web Developer (React.js / Next.js)."""
import os
from build_docs import build_resume, build_letter

OUT = '/home/user/my-resume/applications/2026-08-10'
os.makedirs(OUT, exist_ok=True)

HEADER = {
    'name': 'Sagar Jha',
    'contact': ('Mumbai, India &nbsp;|&nbsp; sagar.jharavi@gmail.com &nbsp;|&nbsp; 8850338145 '
                '&nbsp;|&nbsp; linkedin.com/in/saagar-jha-b26840163 &nbsp;|&nbsp; github.com/sagarjha1846'),
}

SUMMARY = (
    'Senior Software Developer with over 5 years of experience in full-stack web development, working '
    'primarily on the React front end of financial SaaS products. Built a Common UI Library of reusable '
    'components used across internal projects, applied micro frontend architecture to deploy multiple '
    'applications independently, and translated designs and wireframes into production interfaces. '
    'Comfortable owning the full path from UI component to Node.js API and AWS deployment.'
)

SKILLS = [
    ('Front End', 'React, JavaScript, HTML5, CSS3, React Native'),
    ('UI Libraries &amp; Tooling', 'Material-UI, Tailwind CSS, Shadcn UI, Bootstrap, Vite, Socket.io'),
    ('Front-End Architecture', 'Micro frontend architecture, Reusable component libraries, REST API integration'),
    ('Back End', 'Node.js, Express, REST APIs, Microservices'),
    ('Databases', 'PostgreSQL, MongoDB'),
    ('Cloud', 'AWS Amplify, AWS Cognito, AWS S3, AWS Lambda, AWS API Gateway, Firebase'),
    ('Authentication &amp; Access', 'JWT, OAuth, Role-Based Access Control (RBAC)'),
]

EXPERIENCE = [
    {
        'title': 'Senior Software Developer',
        'company': 'Shapoorji Pallonji Finance',
        'location': 'Mumbai, Maharashtra',
        'dates': 'Jul 2022 - Present',
        'bullets': [
            'Built the React interfaces for financial applications in the supply chain finance domain, including '
            'Loan Origination System (LOS), Collateral Management (CLM), Loan Management System (LMS) and '
            'Intelligent Interfacing Engine (IIE).',
            'Developed a Common UI Library of reusable React components adopted across internal projects.',
            'Applied micro frontend architecture to integrate and deploy multiple applications efficiently.',
            'Built role-based access control screens that let admins and users customize UI and workflows through '
            'an admin dashboard and access control management tool.',
            'Implemented authentication flows covering login, sign-up, password reset and user confirmation using '
            'AWS Amplify, Cognito and Lambda functions.',
            'Created a solution for onboarding new applications into existing systems, and designed an '
            'industry-standard approval mechanism that integrates with minimal changes to existing architecture.',
            'Developed end-to-end security solutions and APIs so users reach only the resources they are entitled to.',
            'Applications ship as part of SaaS products including LOS, CLM, LMS, Report Utility, Generic API, GLM '
            'and OCR.',
        ],
    },
    {
        'title': 'Senior Software Developer',
        'company': 'Pangea Tech',
        'location': 'Bangalore',
        'dates': 'Mar 2022 - Jul 2022',
        'bullets': [
            'Translated intricate designs and wireframes into high-quality code for the TuringXai platform, '
            'delivering data processing, analysis and visual rendering screens.',
            'Optimized application performance across a wide range of web devices and browsers by fine-tuning '
            'components.',
            'Created reusable components and frontend libraries that shortened delivery time on later features.',
            'Introduced user-facing features with React JS and Node JS, extending the platform capabilities.',
            'Reviewed application requirements and interface designs, and debugged interface software to keep '
            'the delivered product stable.',
        ],
    },
    {
        'title': 'Software Engineer',
        'company': 'Avotrix Technology / Sony Pictures Networks',
        'location': 'Mumbai, Maharashtra',
        'dates': 'Sep 2020 - Mar 2022',
        'bullets': [
            'Designed user interfaces to ensure a seamless user experience.',
            'Addressed defects across Mobile Android, iOS and web browsers.',
            'Improved user experience by resolving issues in User Interface settings, process flows and reports.',
            'Supported QA and web application development based on PLC technology, managed server-side '
            'configurations and executed end-to-end tests.',
        ],
    },
    {
        'title': 'Software Engineer',
        'company': 'Techera IT Consultancy / LTTS',
        'location': 'Mumbai, Maharashtra',
        'dates': 'Oct 2019 - Jan 2020',
        'bullets': [
            'Verified mobile features across LTE, GSM, VOWIFI, VOLTE and 3G/4G networks in the Telecom domain.',
            'Contributed to development and testing of the Zebra Hawkeye O device Qualcomm baseline upgrade '
            'project, managing test setups and test cases with the development team.',
        ],
    },
]

PROJECTS = [
    {
        'name': 'Distributed Event-Driven Notification System',
        'dates': '05/2023 - 09/2023',
        'bullets': [
            'Built a RabbitMQ and Node.js service delivering real-time notifications to web and mobile clients, '
            'cutting duplicate notifications by 40% through idempotent message handling.',
            'Designed consumer retry strategies, dead-letter queues and priority-based message routing.',
        ],
    },
    {
        'name': 'Invoice Management &amp; Approval Workflow System',
        'dates': '10/2022 - 04/2023',
        'bullets': [
            'Architected a multi-tenant workflow system with role-based access control and a PostgreSQL schema '
            'covering auditing and approval hierarchies.',
            'Integrated third-party APIs for automated invoice reconciliation and status updates.',
        ],
    },
    {
        'name': 'OTP-based Multi-Factor Authentication Service',
        'dates': '07/2022 - 10/2022',
        'bullets': [
            'Built a secure MFA service with session management, device fingerprinting and concurrent login '
            'detection, backed by token-based authentication with Redis caching for low-latency validation.',
        ],
    },
]

EDUCATION = 'BE, Electronic Engineering | VESIT | Jun 2015 - Aug 2019'

build_resume(os.path.join(OUT, 'Sagar_Jha_Resume_ResumeSathi_Frontend_React_NextJS.pdf'),
             HEADER, SUMMARY, SKILLS, EXPERIENCE, PROJECTS, EDUCATION)

LETTER_PARAS = [
    'I am applying for the Frontend Web Developer (React.js / Next.js) role at ResumeSathi.com.',

    'For the past four years at Shapoorji Pallonji Finance I have built the React front end of financial '
    'SaaS products - Loan Origination, Collateral Management and Loan Management systems - along with a '
    'Common UI Library of reusable components used across internal projects. I used micro '
    'frontend architecture so those applications could be integrated and deployed independently, and I '
    'built the access control screens that let admins reshape UI and workflows without a release. Earlier, '
    'at Pangea Tech, I turned detailed designs and wireframes into production code for the TuringXai '
    'platform and tuned components for performance across a wide range of devices and browsers. My day-to-day '
    'toolkit is React with Material-UI, Tailwind, Shadcn UI and Vite, backed by Node.js and Express APIs.',

    'To be straightforward about fit: my production experience is with React rather than Next.js. The '
    'component model, routing and data-fetching concepts carry over directly, and I would expect to be '
    'productive in Next.js quickly, but I would rather flag that than overstate it.',

    'ResumeSathi.com appeals to me because it is a user-facing product where interface quality decides '
    'whether people finish what they came to do - the same problem I have been solving inside enterprise '
    'workflows. I would welcome the chance to discuss the role.',
]

build_letter(os.path.join(OUT, 'Sagar_Jha_CoverLetter_ResumeSathi_Frontend_React_NextJS.pdf'),
             HEADER, '10 August 2026', 'Hiring Team<br/>ResumeSathi.com<br/>Remote',
             LETTER_PARAS, 'Sincerely,<br/>Sagar Jha')

print('done')
