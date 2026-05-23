-- ============================================================================
-- RECROOT DEMO DATA - AI-Powered Recruitment Management System
-- ============================================================================

-- ============================================================================
-- USERS (Recruiters and Candidates)
-- ============================================================================
-- Recruiters (company_id 1-10)
INSERT INTO users (user_id, full_name, email, password_hash, role, created_at) VALUES
(1, 'Sarah Chen', 'sarah.chen@techflow.com', '$2b$12$abcdefghijklmnopqrstuvwxyz123456', 'recruiter', '2026-04-01 09:00:00'),
(2, 'James Williams', 'james@cloudventure.com', '$2b$12$abcdefghijklmnopqrstuvwxyz123456', 'recruiter', '2026-04-02 10:15:00'),
(3, 'Priya Sharma', 'priya.sharma@aiinnovations.com', '$2b$12$abcdefghijklmnopqrstuvwxyz123456', 'recruiter', '2026-04-03 11:30:00'),
(4, 'Marcus Johnson', 'marcus@datastream.com', '$2b$12$abcdefghijklmnopqrstuvwxyz123456', 'recruiter', '2026-04-04 08:45:00'),
(5, 'Elena Rodriguez', 'elena@securenet.com', '$2b$12$abcdefghijklmnopqrstuvwxyz123456', 'recruiter', '2026-04-05 09:30:00'),
(6, 'David Park', 'david@devopshub.com', '$2b$12$abcdefghijklmnopqrstuvwxyz123456', 'recruiter', '2026-04-06 10:00:00'),
(7, 'Lisa Anderson', 'lisa@quantumleap.com', '$2b$12$abcdefghijklmnopqrstuvwxyz123456', 'recruiter', '2026-04-07 14:20:00'),
(8, 'Ahmed Hassan', 'ahmed@neuralpath.com', '$2b$12$abcdefghijklmnopqrstuvwxyz123456', 'recruiter', '2026-04-08 11:00:00'),
(9, 'Sophia Martinez', 'sophia@cloudforge.com', '$2b$12$abcdefghijklmnopqrstuvwxyz123456', 'recruiter', '2026-04-09 09:15:00'),
(10, 'Robert Chen', 'robert@bytescale.com', '$2b$12$abcdefghijklmnopqrstuvwxyz123456', 'recruiter', '2026-04-10 10:45:00'),

-- Candidates
(11, 'Alex Martinez', 'alex.martinez@email.com', '$2b$12$abcdefghijklmnopqrstuvwxyz123456', 'candidate', '2026-04-15 12:00:00'),
(12, 'Rajesh Kumar', 'rajesh.kumar@email.com', '$2b$12$abcdefghijklmnopqrstuvwxyz123456', 'candidate', '2026-04-16 13:20:00'),
(13, 'Emma Thompson', 'emma.thompson@email.com', '$2b$12$abcdefghijklmnopqrstuvwxyz123456', 'candidate', '2026-04-17 14:30:00'),
(14, 'Yuki Tanaka', 'yuki.tanaka@email.com', '$2b$12$abcdefghijklmnopqrstuvwxyz123456', 'candidate', '2026-04-18 15:45:00'),
(15, 'Carlos Silva', 'carlos.silva@email.com', '$2b$12$abcdefghijklmnopqrstuvwxyz123456', 'candidate', '2026-04-19 16:00:00'),
(16, 'Nina Patel', 'nina.patel@email.com', '$2b$12$abcdefghijklmnopqrstuvwxyz123456', 'candidate', '2026-04-20 09:30:00'),
(17, 'Marco Rossi', 'marco.rossi@email.com', '$2b$12$abcdefghijklmnopqrstuvwxyz123456', 'candidate', '2026-04-21 10:15:00'),
(18, 'Lucia Gomez', 'lucia.gomez@email.com', '$2b$12$abcdefghijklmnopqrstuvwxyz123456', 'candidate', '2026-04-22 11:45:00'),
(19, 'Oliver Müller', 'oliver.muller@email.com', '$2b$12$abcdefghijklmnopqrstuvwxyz123456', 'candidate', '2026-04-23 13:00:00'),
(20, 'Asha Desai', 'asha.desai@email.com', '$2b$12$abcdefghijklmnopqrstuvwxyz123456', 'candidate', '2026-04-24 14:30:00'),
(21, 'Viktor Petrov', 'viktor.petrov@email.com', '$2b$12$abcdefghijklmnopqrstuvwxyz123456', 'candidate', '2026-04-25 15:00:00'),
(22, 'Sophia Laurent', 'sophia.laurent@email.com', '$2b$12$abcdefghijklmnopqrstuvwxyz123456', 'candidate', '2026-04-26 16:20:00'),
(23, 'Wei Chen', 'wei.chen@email.com', '$2b$12$abcdefghijklmnopqrstuvwxyz123456', 'candidate', '2026-04-27 09:00:00'),
(24, 'Amira Al-Rashid', 'amira.alrashid@email.com', '$2b$12$abcdefghijklmnopqrstuvwxyz123456', 'candidate', '2026-04-28 10:30:00'),
(25, 'Lucas Santos', 'lucas.santos@email.com', '$2b$12$abcdefghijklmnopqrstuvwxyz123456', 'candidate', '2026-04-29 12:00:00');

-- ============================================================================
-- COMPANIES
-- ============================================================================
INSERT INTO companies (company_id, user_id, company_name, industry, location, created_at) VALUES
(1, 1, 'TechFlow Labs', 'SaaS & Cloud', 'San Francisco, CA', '2026-04-01 09:00:00'),
(2, 2, 'CloudVenture', 'Cloud Infrastructure', 'Seattle, WA', '2026-04-02 10:15:00'),
(3, 3, 'AI Innovations Inc', 'Artificial Intelligence', 'Boston, MA', '2026-04-03 11:30:00'),
(4, 4, 'DataStream Solutions', 'Big Data & Analytics', 'Austin, TX', '2026-04-04 08:45:00'),
(5, 5, 'SecureNet Systems', 'Cybersecurity', 'New York, NY', '2026-04-05 09:30:00'),
(6, 6, 'DevOps Hub', 'Infrastructure & DevOps', 'Portland, OR', '2026-04-06 10:00:00'),
(7, 7, 'QuantumLeap Technologies', 'Quantum Computing', 'Toronto, Canada', '2026-04-07 14:20:00'),
(8, 8, 'NeuralPath AI', 'Machine Learning', 'London, UK', '2026-04-08 11:00:00'),
(9, 9, 'CloudForge Industries', 'Edge Computing', 'Berlin, Germany', '2026-04-09 09:15:00'),
(10, 10, 'ByteScale Ventures', 'Full Stack Development', 'Singapore', '2026-04-10 10:45:00');

-- ============================================================================
-- CANDIDATES
-- ============================================================================
INSERT INTO candidates (candidate_id, user_id, skills, experience_years, education) VALUES
(1, 11, 'Python, Flask, React, PostgreSQL, AWS, Docker, Kubernetes', 6, 'BS Computer Science, Stanford University'),
(2, 12, 'Java, Spring Boot, Microservices, GCP, Apache Kafka, CI/CD', 8, 'BE Information Technology, IIT Delhi'),
(3, 13, 'TypeScript, Node.js, GraphQL, MongoDB, Redis, Linux', 5, 'BS Software Engineering, MIT'),
(4, 14, 'Python, TensorFlow, PyTorch, SQL, Spark, Hadoop', 7, 'MS Machine Learning, Carnegie Mellon University'),
(5, 15, 'Go, Rust, C++, System Design, Protocol Buffers, gRPC', 9, 'BS Computer Engineering, UC Berkeley'),
(6, 16, 'Python, Django, FastAPI, MySQL, Elasticsearch, Docker', 4, 'BS Information Systems, University of Washington'),
(7, 17, 'JavaScript, Vue.js, TypeScript, CSS, UI/UX, Figma', 5, 'BFA Digital Design, Rhode Island School of Design'),
(8, 18, 'AWS, Terraform, Ansible, Prometheus, ELK Stack, Jenkins', 7, 'BE Cloud Computing, Universidad Nacional Autónoma de México'),
(9, 19, 'Python, Cybersecurity, Penetration Testing, Wireshark, SSL/TLS', 6, 'MS Cybersecurity, Technische Universität Berlin'),
(10, 20, 'React, Next.js, Redux, Tailwind CSS, Webpack, Testing', 4, 'BS Web Development, Georgia Institute of Technology'),
(11, 21, 'PostgreSQL, MongoDB, Data Architecture, ETL, Apache Spark', 8, 'MS Data Science, Moscow Institute of Physics and Technology'),
(12, 22, 'Node.js, Express, REST APIs, OAuth, WebSockets, Jest', 5, 'BS Information Technology, Sorbonne Université'),
(13, 23, 'Python, NLP, BERT, GPT Integration, LangChain, Streamlit', 6, 'MS Computer Science, Tsinghua University'),
(14, 24, 'iOS, Swift, SwiftUI, CoreData, ARKit, Firebase', 5, 'BS Software Engineering, American University of Sharjah'),
(15, 25, 'DevOps, Kubernetes, Helm, ArgoCD, GitOps, Helm Charts', 7, 'BE Information Technology, Universidade de São Paulo');

-- ============================================================================
-- RESUMES
-- ============================================================================
INSERT INTO resumes (resume_id, candidate_id, file_path, extracted_text, uploaded_at) VALUES
(1, 1, '/resumes/alex_martinez_fullstack.pdf', 'Full Stack Developer with 6 years experience. Expert in Python Flask, React, PostgreSQL. Led team of 5 developers building microservices. AWS certified. Strong system design fundamentals.', '2026-04-15 12:30:00'),
(2, 2, '/resumes/rajesh_kumar_backend.pdf', 'Senior Backend Engineer. 8 years building scalable Java Spring Boot applications. Expertise in distributed systems, microservices, Apache Kafka. Led migration of monolith to microservices reducing latency by 60%.', '2026-04-16 13:45:00'),
(3, 3, '/resumes/emma_thompson_fullstack.pdf', 'Full Stack Developer with Node.js and React expertise. 5 years building GraphQL APIs and real-time applications. MongoDB specialist. Mentored 3 junior developers.', '2026-04-17 14:50:00'),
(4, 4, '/resumes/yuki_tanaka_ml.pdf', 'Machine Learning Engineer. 7 years in deep learning and NLP. Expert in TensorFlow, PyTorch. Published 5 papers on neural networks. Built recommendation systems serving 1M+ users.', '2026-04-18 15:15:00'),
(5, 5, '/resumes/carlos_silva_systems.pdf', 'Systems Engineer. 9 years low-level programming in Go, Rust, C++. Designed high-performance distributed systems. Expert in concurrent programming and protocol design. 2 patents filed.', '2026-04-19 16:30:00'),
(6, 6, '/resumes/nina_patel_backend.pdf', 'Backend Developer. 4 years Django and FastAPI expertise. Built REST APIs for SaaS platforms. MySQL and Elasticsearch optimization specialist. Reduced query latency by 40%.', '2026-04-20 09:50:00'),
(7, 7, '/resumes/marco_rossi_frontend.pdf', 'Frontend Engineer. 5 years Vue.js and modern CSS expertise. Accessibility and performance specialist. Improved Core Web Vitals score by 35%. Strong UI/UX collaboration skills.', '2026-04-21 10:35:00'),
(8, 8, '/resumes/lucia_gomez_devops.pdf', 'DevOps Engineer. 7 years AWS and infrastructure expertise. Built Terraform modules reducing deployment time by 70%. Expert in monitoring with Prometheus and ELK Stack.', '2026-04-22 12:00:00'),
(9, 9, '/resumes/oliver_muller_security.pdf', 'Security Engineer. 6 years penetration testing and vulnerability assessment. Certified Ethical Hacker. Led security audit for 10+ enterprises. Expert in SSL/TLS and cryptography.', '2026-04-23 13:25:00'),
(10, 10, '/resumes/asha_desai_frontend.pdf', 'React Developer. 4 years building high-performance UIs. Redux and Next.js expert. Automated testing with Jest and Cypress. Improved Lighthouse score to 95+.', '2026-04-24 14:50:00'),
(11, 11, '/resumes/viktor_petrov_data.pdf', 'Data Engineer. 8 years designing data pipelines. PostgreSQL and MongoDB expertise. Built ETL systems processing 100GB+ daily. Apache Spark specialist.', '2026-04-25 15:20:00'),
(12, 12, '/resumes/sophia_laurent_backend.pdf', 'Node.js Backend Developer. 5 years building scalable REST APIs. Express and OAuth expert. WebSocket specialist for real-time applications. Jest testing expert.', '2026-04-26 16:40:00'),
(13, 13, '/resumes/wei_chen_ai.pdf', 'AI/ML Developer. 6 years NLP and LLM expertise. Worked with BERT and GPT models. LangChain and Streamlit specialist. Built chatbots for enterprise clients.', '2026-04-27 09:30:00'),
(14, 14, '/resumes/amira_alrashid_mobile.pdf', 'iOS Developer. 5 years native Swift development. SwiftUI and CoreData expertise. ARKit specialist. Published 3 apps on App Store with 50k+ downloads.', '2026-04-28 11:00:00'),
(15, 15, '/resumes/lucas_santos_devops.pdf', 'DevOps Engineer. 7 years Kubernetes and container orchestration. Helm and ArgoCD expert. GitOps specialist. Automated CI/CD pipelines for 20+ microservices.', '2026-04-29 12:35:00');

-- ============================================================================
-- JOBS
-- ============================================================================
INSERT INTO jobs (job_id, company_id, title, description, requirements, status, anonymous, deadline, job_type, salary_range, created_at) VALUES
(1, 1, 'Senior Full Stack Engineer', 'Build scalable web applications using Python Flask and React. Work on distributed systems and cloud infrastructure. Lead technical initiatives.', 'Python, Flask, React, PostgreSQL, AWS, Kubernetes, 6+ years experience', 'open', 0, '2026-06-15', 'Full-time', '150k-200k', '2026-05-01 09:00:00'),
(2, 1, 'ML Engineer - NLP Focus', 'Develop advanced NLP models for content analysis. Research and implement cutting-edge LLM applications. Publish research findings.', 'Python, TensorFlow, PyTorch, NLP, ML fundamentals, 5+ years', 'open', 0, '2026-06-20', 'Full-time', '160k-210k', '2026-05-02 10:30:00'),
(3, 2, 'Cloud Infrastructure Engineer', 'Design and implement cloud solutions on GCP. Optimize infrastructure for cost and performance. Implement IaC using Terraform.', 'GCP, Terraform, Kubernetes, CI/CD, 7+ years experience', 'open', 0, '2026-06-10', 'Full-time', '140k-190k', '2026-05-03 11:15:00'),
(4, 2, 'Backend Engineer - Go', 'Build high-performance microservices using Go. Design distributed systems. Optimize for latency and throughput.', 'Go, gRPC, Protocol Buffers, Microservices, 5+ years', 'open', 0, '2026-06-25', 'Full-time', '130k-180k', '2026-05-04 09:45:00'),
(5, 3, 'Deep Learning Research Engineer', 'Research and develop deep learning models for computer vision. Publish papers in top conferences. Implement state-of-the-art architectures.', 'Python, Deep Learning, Computer Vision, PyTorch, 6+ years, PhD preferred', 'open', 0, '2026-07-01', 'Full-time', '170k-230k', '2026-05-05 14:20:00'),
(6, 3, 'AI Platform Engineer', 'Build infrastructure for deploying and managing ML models. Develop APIs for model serving. Optimize inference performance.', 'Python, FastAPI, TensorFlow Serving, Docker, Kubernetes, 4+ years', 'open', 0, '2026-06-30', 'Full-time', '120k-160k', '2026-05-06 10:00:00'),
(7, 4, 'Data Engineer - Big Data', 'Design ETL pipelines processing petabyte-scale data. Implement distributed systems using Spark and Hadoop. Optimize data warehousing.', 'Python, Spark, Hadoop, SQL, 7+ years experience', 'closed', 0, '2026-05-20', 'Full-time', '140k-190k', '2026-04-20 09:30:00'),
(8, 4, 'Analytics Engineer', 'Build analytics platforms and dashboards. Design data models. Implement dbt and analytics engineering best practices.', 'SQL, dbt, Tableau, Python, Snowflake, 3+ years', 'open', 0, '2026-06-18', 'Full-time', '100k-140k', '2026-05-07 11:00:00'),
(9, 5, 'Security Engineer - Cryptography', 'Design and implement cryptographic solutions. Conduct security audits. Develop hardening guidelines.', 'Cryptography, C++, Python, Security fundamentals, 6+ years', 'open', 0, '2026-07-05', 'Full-time', '145k-195k', '2026-05-08 13:45:00'),
(10, 5, 'Penetration Testing Engineer', 'Perform security assessments and penetration testing. Identify vulnerabilities and recommend mitigations. Develop security tooling.', 'CEH, OSCP, Penetration Testing, Linux, 5+ years', 'open', 0, '2026-06-28', 'Full-time', '130k-170k', '2026-05-09 15:30:00'),
(11, 6, 'DevOps Engineer - Platform Team', 'Build and maintain Kubernetes infrastructure. Implement GitOps workflows. Automate deployment processes.', 'Kubernetes, Helm, ArgoCD, Terraform, 6+ years', 'open', 0, '2026-07-10', 'Full-time', '135k-185k', '2026-05-10 09:15:00'),
(12, 6, 'SRE - Reliability Focus', 'Ensure system reliability and performance. Implement monitoring and alerting. Design on-call processes and runbooks.', 'Linux, Prometheus, Grafana, Incident Management, 5+ years', 'open', 0, '2026-06-22', 'Full-time', '140k-190k', '2026-05-11 10:45:00'),
(13, 7, 'Quantum Algorithm Developer', 'Research and develop quantum algorithms. Work with Qiskit and quantum simulators. Publish research.', 'Quantum Computing, Python, Linear Algebra, 5+ years or PhD', 'open', 0, '2026-07-15', 'Full-time', '160k-220k', '2026-05-12 14:00:00'),
(14, 8, 'ML Ops Engineer', 'Build systems for deploying and monitoring ML models. Implement model versioning and experimentation platforms.', 'Python, MLflow, Docker, Kubernetes, 4+ years', 'open', 0, '2026-06-25', 'Full-time', '115k-155k', '2026-05-13 11:30:00'),
(15, 8, 'Computer Vision Engineer', 'Develop computer vision algorithms for edge devices. Optimize models for mobile deployment. Work with OpenCV and TensorFlow Lite.', 'Python, OpenCV, TensorFlow Lite, C++, 5+ years', 'open', 0, '2026-07-08', 'Full-time', '130k-180k', '2026-05-14 09:00:00'),
(16, 9, 'Edge Computing Architect', 'Design edge computing solutions. Optimize for latency and bandwidth. Implement distributed inference systems.', 'Edge Computing, IoT, MQTT, Protocol Buffers, 7+ years', 'open', 0, '2026-07-12', 'Full-time', '150k-210k', '2026-05-15 13:20:00'),
(17, 9, 'Firmware Engineer', 'Develop embedded systems firmware. Work with real-time operating systems. Optimize for resource constraints.', 'C, Embedded Systems, RTOS, ARM, 6+ years', 'open', 0, '2026-07-01', 'Full-time', '125k-175k', '2026-05-16 10:15:00'),
(18, 10, 'React Native Developer', 'Build cross-platform mobile applications using React Native. Implement native modules for iOS/Android. Work on performance optimization.', 'React Native, JavaScript, TypeScript, iOS/Android, 4+ years', 'open', 0, '2026-06-20', 'Full-time', '110k-150k', '2026-05-17 11:00:00'),
(19, 10, 'Full Stack Engineer - Startup', 'Build end-to-end features for SaaS platform. Work with modern stack. Rapid iteration environment.', 'React, Node.js, TypeScript, PostgreSQL, Docker, 3+ years', 'open', 0, '2026-06-15', 'Full-time', '100k-140k', '2026-05-18 09:30:00'),
(20, 10, 'Senior Software Architect', 'Design system architecture for high-scale applications. Lead technical strategy. Mentor engineering team.', 'System Design, Distributed Systems, 10+ years, CS fundamentals', 'open', 0, '2026-07-20', 'Full-time', '180k-250k', '2026-05-19 14:45:00');

-- ============================================================================
-- APPLICATIONS
-- ============================================================================
INSERT INTO applications (application_id, candidate_id, job_id, resume_id, status, ai_score, ai_feedback, applied_at) VALUES
(1, 1, 1, 1, 'shortlisted', 92, 'Excellent match. Strong Python/Flask expertise. Kubernetes experience aligns perfectly. Leadership demonstrated.', '2026-05-01 13:00:00'),
(2, 2, 4, 2, 'shortlisted', 88, 'Strong Go background. Microservices architecture experience. Meets all requirements.', '2026-05-02 14:30:00'),
(3, 3, 1, 3, 'interview_scheduled', 85, 'Good full-stack capabilities. Node.js strong. GraphQL API design experience valuable.', '2026-05-03 09:15:00'),
(4, 4, 5, 4, 'interview_scheduled', 94, 'Outstanding match for ML research role. Deep learning expertise. Publications align with role.', '2026-05-04 10:45:00'),
(5, 5, 4, 5, 'hired', 91, 'Perfect system design fit. Go expertise. Performance optimization background. Highly recommended.', '2026-05-05 11:20:00'),
(6, 6, 6, 6, 'pending', 78, 'Meets basic requirements. FastAPI experience relevant. Could use more ML infrastructure experience.', '2026-05-06 12:30:00'),
(7, 7, 18, 7, 'shortlisted', 82, 'Vue.js to React transition possible. UI expertise relevant. Performance optimization valuable.', '2026-05-07 13:45:00'),
(8, 8, 11, 8, 'interview_scheduled', 89, 'Strong Kubernetes background. Terraform expertise. ArgoCD experience direct match.', '2026-05-08 14:15:00'),
(9, 9, 9, 9, 'shortlisted', 87, 'Penetration testing background applicable to security engineering. Cryptography fundamentals present.', '2026-05-09 15:30:00'),
(10, 10, 1, 10, 'pending', 75, 'React skills solid. Less backend experience. Would benefit from Python/Flask learning.', '2026-05-10 09:00:00'),
(11, 11, 7, 11, 'shortlisted', 86, 'PostgreSQL expertise strong. Data architecture experience. Spark background valuable.', '2026-05-11 10:20:00'),
(12, 12, 6, 12, 'pending', 79, 'Node.js and backend API experience relevant. OAuth expertise valuable. ML infrastructure learning curve.', '2026-05-12 11:40:00'),
(13, 13, 5, 13, 'rejected', 62, 'NLP focus different from CV/DL research role. LLM experience not directly aligned.', '2026-05-13 13:00:00'),
(14, 14, 18, 14, 'interview_scheduled', 84, 'iOS expertise transferable to React Native. Mobile optimization background relevant.', '2026-05-14 14:25:00'),
(15, 15, 11, 15, 'hired', 93, 'Perfect DevOps match. Kubernetes and Helm expert. ArgoCD direct experience. Highly recommended.', '2026-05-15 15:50:00'),
(16, 1, 2, 1, 'rejected', 68, 'Full-stack focus. ML background limited. Would require significant NLP upskilling.', '2026-05-16 09:30:00'),
(17, 4, 15, 4, 'pending', 81, 'Deep learning expertise applicable. Computer vision fundamentals present. TensorFlow Lite learning needed.', '2026-05-17 10:15:00'),
(18, 8, 12, 8, 'shortlisted', 88, 'SRE background strong. Monitoring expertise. Incident management experience valuable.', '2026-05-18 11:45:00'),
(19, 3, 19, 3, 'shortlisted', 86, 'Full stack fit. React and Node.js expertise. PostgreSQL knowledge. Fast learner profile.', '2026-05-19 12:30:00'),
(20, 2, 3, 2, 'pending', 77, 'Java/Spring background. GCP learning curve. Terraform basics need development.', '2026-05-20 14:00:00');

-- ============================================================================
-- INTERVIEWS
-- ============================================================================
INSERT INTO interviews (interview_id, application_id, scheduled_at, ai_questions, feedback) VALUES
(1, 3, '2026-05-25 10:00:00', '[
  "Design a real-time notification system for 10M users. What databases would you use?",
  "Explain how you would optimize GraphQL queries in a high-traffic API.",
  "Walk us through your approach to implementing WebSocket connection pooling.",
  "How do you handle database transactions in microservices architecture?"
]', 'Strong technical depth. Good communication. Ask follow-up questions effectively. Recommend second round.'),
(2, 4, '2026-05-26 14:30:00', '[
  "Describe your most impactful deep learning project and the techniques used.",
  "How would you improve inference latency of a transformer model by 50%?",
  "Explain multi-head attention in detail and architectural improvements.",
  "What strategies do you use for handling class imbalance in datasets?"
]', 'Exceptional expertise. Published researcher. Excellent communication. Immediate offer.'),
(3, 8, '2026-05-27 09:15:00', '[
  "Design Kubernetes infrastructure for 1000+ microservices with SLA requirements.",
  "How do you implement GitOps workflows? What are trade-offs vs traditional CI/CD?",
  "Explain your approach to cross-cluster failover and disaster recovery.",
  "How do you optimize Helm charts for multi-environment deployment?"
]', 'Extensive platform experience. Clear architectural thinking. Recommend hire.'),
(4, 7, '2026-05-28 11:00:00', '[
  "How would you migrate a Vue.js app to React? What are key architectural differences?",
  "Explain your approach to performance optimization. Tools you use?",
  "Walk us through building an accessible component. WCAG standards you follow?",
  "How do you approach CSS-in-JS vs utility frameworks?"
]', 'Good technical foundation. Quick learner. Could strengthen TypeScript skills.'),
(5, 18, '2026-05-29 15:00:00', '[
  "Design a monitoring and alerting system for 500+ services. How do you prevent alert fatigue?",
  "Walk us through your incident response process and tools used.",
  "How do you balance SLO/SLI/SLA requirements? Give examples.",
  "Explain your approach to cost optimization in cloud infrastructure."
]', 'Strong operational mindset. Good incident management practices. Recommend hire.'),
(6, 14, '2026-05-30 13:30:00', '[
  "Explain key differences between Swift and React Native. Trade-offs?",
  "How would you implement native module for performance-critical operation?",
  "Walk us through handling offline sync in mobile app.",
  "Describe your approach to testing React Native applications."
]', 'Mobile expertise clear. React learning quick. Some React Native patterns need learning.'),
(7, 1, '2026-05-31 10:30:00', '[
  "Design a distributed system to handle 100K requests/second. Architecture decisions?",
  "Explain your approach to database sharding at scale.",
  "How do you ensure data consistency in microservices? Saga pattern pros/cons?",
  "Walk us through your biggest scaling challenge and solution."
]', 'Senior-level thinking. Extensive system design experience. Recommend immediate hire.'),
(8, 19, '2026-06-01 14:00:00', '[
  "Build a full-stack feature from scratch. Walk through your approach.",
  "How do you approach testing? Unit, integration, E2E strategies?",
  "Explain your CI/CD pipeline design. Tools and best practices?",
  "How do you balance moving fast vs maintaining code quality?"
]', 'Pragmatic approach. Good full-stack thinking. Strong problem-solving.'),
(9, 9, '2026-06-02 11:15:00', '[
  "Explain your penetration testing methodology. Frameworks used?",
  "Walk us through finding and reporting a critical vulnerability.",
  "How do you approach SSL/TLS security audits?",
  "What are common cryptographic implementation mistakes you find?"
]', 'Deep security expertise. Practical experience evident. Recommend hire.'),
(10, 11, '2026-06-03 09:45:00', '[
  "Design ETL pipeline to process 100GB daily data. Technology choices?",
  "Explain your approach to data quality and validation.",
  "How do you handle slowly changing dimensions in data warehouse?",
  "Walk us through optimizing a slow Spark job."
]', 'Data architecture knowledge solid. SQL optimization clear. Recommend hire.');

-- ============================================================================
-- NOTIFICATIONS
-- ============================================================================
INSERT INTO notifications (notification_id, user_id, message, is_read, created_at) VALUES
(1, 11, 'Your application to Senior Full Stack Engineer at TechFlow Labs has been shortlisted!', 1, '2026-05-01 13:15:00'),
(2, 12, 'Your application to Backend Engineer - Go at CloudVenture has been shortlisted!', 1, '2026-05-02 14:45:00'),
(3, 13, 'Interview scheduled: Full Stack Developer at TechFlow Labs on 2026-05-25 at 10:00 AM', 1, '2026-05-03 09:30:00'),
(4, 14, 'Your application to Deep Learning Research Engineer at AI Innovations Inc has been shortlisted!', 0, '2026-05-04 11:00:00'),
(5, 15, 'Congratulations! You have been hired for Backend Engineer - Go at CloudVenture', 1, '2026-05-05 11:35:00'),
(6, 16, 'Your application to AI Platform Engineer at AI Innovations Inc is under review', 0, '2026-05-06 12:45:00'),
(7, 17, 'Your application to React Native Developer at ByteScale Ventures has been shortlisted!', 1, '2026-05-07 14:00:00'),
(8, 18, 'Interview scheduled: DevOps Engineer - Platform Team at DevOps Hub on 2026-05-27 at 09:15 AM', 0, '2026-05-08 14:30:00'),
(9, 19, 'Your application to Security Engineer - Cryptography at SecureNet Systems has been shortlisted!', 1, '2026-05-09 15:45:00'),
(10, 20, 'Your application to Senior Full Stack Engineer at TechFlow Labs is under review', 0, '2026-05-10 09:15:00'),
(11, 11, 'Interview scheduled: Senior Full Stack Engineer at TechFlow Labs on 2026-05-31 at 10:30 AM', 1, '2026-05-11 10:35:00'),
(12, 21, 'Your application to Data Engineer - Big Data at DataStream Solutions has been shortlisted!', 0, '2026-05-12 11:55:00'),
(13, 22, 'Your application to AI Platform Engineer at AI Innovations Inc is under review', 0, '2026-05-13 13:15:00'),
(14, 23, 'Your application to Deep Learning Research Engineer at AI Innovations Inc was not successful', 1, '2026-05-13 13:30:00'),
(15, 24, 'Interview scheduled: React Native Developer at ByteScale Ventures on 2026-05-30 at 13:30 PM', 1, '2026-05-14 14:40:00'),
(16, 25, 'Congratulations! You have been hired for DevOps Engineer - Platform Team at DevOps Hub', 1, '2026-05-15 16:05:00'),
(17, 1, 'New application received for Senior Full Stack Engineer position', 0, '2026-05-16 09:45:00'),
(18, 4, 'Your candidate Alex Martinez has completed interview for Senior Full Stack Engineer', 1, '2026-05-31 11:00:00'),
(19, 6, 'Interview scheduled: SRE - Reliability Focus at DevOps Hub on 2026-05-29 at 15:00 PM', 0, '2026-05-18 12:00:00'),
(20, 3, 'New applications received: 2 candidates applied to ML Engineer - NLP Focus', 1, '2026-05-20 14:30:00');
