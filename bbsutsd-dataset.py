"""
BBS-UTECH Knowledge Base & Production Chatbot Dataset
Institution: Benazir Bhutto Shaheed University of Technology and Skill Development (BBS-UTECH), Khairpur Mirs, Sindh
Source: BBS-UTECH Official Portal (https://bbsutsd.edu.pk/)
Version: 1.0.0 | Updated: 2026-10-11
Production-ready dictionary & list data structures for BBS-UTECH chatbot & RAG ingestion.
"""

from typing import List, Dict, Any, Optional

DATASET_METADATA: Dict[str, Any] = {
    "title": "BBS-UTECH Knowledge Base & Production Chatbot Dataset",
    "institution": "Benazir Bhutto Shaheed University of Technology and Skill Development (BBS-UTECH), Khairpur Mirs, Sindh",
    "version": "1.0.0",
    "source": "BBS-UTECH Official Portal (https://bbsutsd.edu.pk/)",
    "last_updated": "2026-10-11",
    "description": "Production-grade, fully ground-truth curated Q&A and semantic chunk dataset for university chatbots, RAG systems, and virtual assistants.",
    "chunking_strategy": "Hierarchical & Semantic Entity Chunking with Context Metadata Injection",
    "total_records": 41
}

# Full Golden Q&A Dataset as a List of Dictionaries
BBSUTSD_QNA_DATASET: List[Dict[str, Any]] = [
    {
        "id": "BBS-INS-001",
        "category": "Institutional Identity",
        "sub_category": "Overview & Status",
        "target_persona": [
            "all",
            "prospective_student",
            "parent"
        ],
        "intent": "university_status_and_identity",
        "primary_question": "What is BBS-UTECH and where is it located?",
        "question_variations": [
            "What does BBS-UTECH stand for?",
            "Is BBS-UTECH the first technical university in Sindh?",
            "Where is Benazir Bhutto Shaheed University of Technology located?",
            "Which city is BBS-UTECH in?"
        ],
        "answer": "BBS-UTECH stands for the Benazir Bhutto Shaheed University of Technology and Skill Development. It is situated in Khairpur Mirs (postal code 66020), Sindh, Pakistan, and is recognized as the first technical university in Sindh.",
        "source_url": "https://bbsutsd.edu.pk/introduction/",
        "citation": "Passages 1, 3, 32",
        "keywords": [
            "BBS-UTECH",
            "Khairpur Mirs",
            "technical university",
            "Sindh",
            "location"
        ]
    },
    {
        "id": "BBS-INS-002",
        "category": "Institutional Identity",
        "sub_category": "Historical Background",
        "target_persona": [
            "prospective_student",
            "parent",
            "researcher"
        ],
        "intent": "university_historical_timeline",
        "primary_question": "What is the historical evolution of BBS-UTECH?",
        "question_variations": [
            "How was BBS-UTECH established?",
            "What was the original name of BBS-UTECH?",
            "When was the institute upgraded to a Polytechnic and GCT Khairpur?",
            "Tell me about the history of Sir Ali Murad Technical Institute."
        ],
        "answer": "The institution originated as 'Sir Ali Murad Technical Institute'. In 1962, the Government of West Pakistan elevated it to the status of a Polytechnic Institute. In 1974, it was further upgraded to 'Government College of Technology (GCT), Khairpur' to deliver Bachelor of Technology (B.Tech) degree programs before being chartered as a full-fledged technical university.",
        "source_url": "https://bbsutsd.edu.pk/history/",
        "citation": "Passages 1, 28",
        "keywords": [
            "Sir Ali Murad Technical Institute",
            "1962",
            "1974",
            "Polytechnic",
            "GCT Khairpur",
            "B.Tech"
        ]
    },
    {
        "id": "BBS-INS-003",
        "category": "Leadership & Governance",
        "sub_category": "Vice Chancellor",
        "target_persona": [
            "all",
            "faculty",
            "student"
        ],
        "intent": "leadership_vice_chancellor_details",
        "primary_question": "Who is the Vice Chancellor of BBS-UTECH and what is his vision?",
        "question_variations": [
            "Who is heading BBS-UTECH as VC?",
            "What is the message of the Vice Chancellor?",
            "Who is Prof. Dr. Rasool Bux Mahar?",
            "What priorities does the Vice Chancellor emphasize for students?"
        ],
        "answer": "The Vice Chancellor of BBS-UTECH is Prof. Dr. Rasool Bux Mahar. His vision centers on advancing the university into a state-of-the-art institution, empowering students from less-privileged backgrounds through hands-on technical training, industrial internships, cutting-edge AI and information engineering research, and strong ethical values.",
        "source_url": "https://bbsutsd.edu.pk/vice-chancellor-message/",
        "citation": "Passages 2, 3, 4, 5",
        "keywords": [
            "Vice Chancellor",
            "Prof. Dr. Rasool Bux Mahar",
            "hands-on experience",
            "internships",
            "AI",
            "less privileged"
        ]
    },
    {
        "id": "BBS-INS-004",
        "category": "Institutional Identity",
        "sub_category": "Mission & Objectives",
        "target_persona": [
            "all",
            "visitor"
        ],
        "intent": "university_mission_statement",
        "primary_question": "What is the core mission of BBS-UTECH?",
        "question_variations": [
            "What is BBS-UTECH's mission statement?",
            "What are the aims and goals of BBS-UTECH?",
            "What values does BBS-UTECH focus on?"
        ],
        "answer": "The mission of BBS-UTECH is to empower the community with hands-on technological knowledge through a high-quality teaching and research environment, innovative tools and techniques, and entrepreneurial and global leadership skills, underpinned by a consciousness of ethical norms and values.",
        "source_url": "https://bbsutsd.edu.pk/vision-mission/",
        "citation": "Passage 4",
        "keywords": [
            "mission",
            "vision",
            "hands-on",
            "entrepreneurial skills",
            "ethical values"
        ]
    },
    {
        "id": "BBS-INS-005",
        "category": "Governance & Administration",
        "sub_category": "Academic Deans & Directorates",
        "target_persona": [
            "student",
            "faculty"
        ],
        "intent": "administrative_structure_deans",
        "primary_question": "What faculties and administrative directorates operate at BBS-UTECH?",
        "question_variations": [
            "Who are the deans at BBS-UTECH?",
            "What is FoET and FoSD?",
            "Does BBS-UTECH have a postgraduate directorate?",
            "What administrative bodies govern BBS-UTECH?"
        ],
        "answer": "BBS-UTECH is organized under the Dean Faculty of Engineering Technology (FoET) and the Dean Faculty of Skill Development (FoSD). It operates the Directorate of Postgraduate Studies (PGS), Registrar Office, Syndicate authority, ORIC, QEC, ILCO, CCESC, and SFAO.",
        "source_url": "https://bbsutsd.edu.pk/administration-pages/",
        "citation": "Passage 1",
        "keywords": [
            "Dean FoET",
            "Dean FoSD",
            "Directorate of PGS",
            "Syndicate",
            "Registrar",
            "ORIC",
            "QEC"
        ]
    },
    {
        "id": "BBS-ACAD-001",
        "category": "Academic Programs",
        "sub_category": "Civil Engineering Technology",
        "target_persona": [
            "prospective_student",
            "enrolled_student",
            "parent"
        ],
        "intent": "program_cet_details",
        "primary_question": "What details are available about the BSc Civil Engineering Technology program?",
        "question_variations": [
            "Does BBS-UTECH offer Civil Technology?",
            "Is Civil Engineering Technology NTC accredited?",
            "What industrial linkages does the Civil Department have?",
            "Why choose Civil Engineering Technology at BBS-UTECH?"
        ],
        "answer": "BSc Civil Engineering Technology is the leading discipline at BBS-UTECH in terms of student enrollment, faculty, and infrastructure. Accredited by the National Technology Council (NTC), the department features well-equipped classrooms and laboratories and maintains active industrial linkages with PHED, WAPDA, NESPAK, NHA, the C&W Department, Works & Services Department, and the Irrigation Department.",
        "source_url": "https://bbsutsd.edu.pk/departments-list/cet/",
        "citation": "Passages 4, 15, 22",
        "keywords": [
            "Civil Engineering Technology",
            "CET",
            "NTC",
            "PHED",
            "WAPDA",
            "NESPAK",
            "NHA",
            "Irrigation Department"
        ]
    },
    {
        "id": "BBS-ACAD-002",
        "category": "Academic Programs",
        "sub_category": "Electrical Engineering Technology",
        "target_persona": [
            "prospective_student",
            "enrolled_student",
            "parent"
        ],
        "intent": "program_eet_details",
        "primary_question": "What does the Bachelor of Engineering Technology in Electrical program offer?",
        "question_variations": [
            "What subjects are taught in Electrical Engineering Technology?",
            "What career opportunities exist for Electrical Technology graduates?",
            "Is Electrical Technology offered as a 4-year degree?"
        ],
        "answer": "The 4-year NTC-accredited Bachelor of Engineering Technology in Electrical covers the generation, transmission, distribution, control, and utilization of electrical energy. Coursework covers electrical measurements, electrical circuits, electrical machines, and advanced electronics, preparing graduates for public and private industrial roles.",
        "source_url": "https://bbsutsd.edu.pk/departments-list/eet/",
        "citation": "Passages 4, 13, 20",
        "keywords": [
            "Electrical Engineering Technology",
            "EET",
            "generation",
            "transmission",
            "circuits",
            "machines",
            "NTC"
        ]
    },
    {
        "id": "BBS-ACAD-003",
        "category": "Academic Programs",
        "sub_category": "Mechanical Engineering Technology",
        "target_persona": [
            "prospective_student",
            "enrolled_student",
            "parent"
        ],
        "intent": "program_met_details",
        "primary_question": "What is the focus of the Bachelor of Engineering Technology in Mechanical?",
        "question_variations": [
            "What skills do mechanical engineering technologists learn at BBS-UTECH?",
            "Does BBS-UTECH offer BS Mechanical Technology?",
            "What jobs can graduates of Mechanical Technology get?"
        ],
        "answer": "The 4-year NTC-accredited Bachelor of Engineering Technology in Mechanical focuses on practical applications of science and engineering to resolve real-world mechanical problems. Technologists gain hands-on abilities to operate technical equipment, supervise manufacturing and construction projects, serve as technical representatives, and manufacture consumer goods.",
        "source_url": "https://bbsutsd.edu.pk/departments-list/met/",
        "citation": "Passages 4, 14, 21",
        "keywords": [
            "Mechanical Engineering Technology",
            "MET",
            "hands-on skills",
            "manufacturing",
            "construction",
            "NTC"
        ]
    },
    {
        "id": "BBS-ACAD-004",
        "category": "Academic Programs",
        "sub_category": "Electronics Engineering Technology",
        "target_persona": [
            "prospective_student",
            "enrolled_student"
        ],
        "intent": "program_eset_details",
        "primary_question": "What is the objective of the Bachelor of Engineering Technology in Electronics?",
        "question_variations": [
            "Does BBS-UTECH have an Electronics Engineering Technology program?",
            "What is the focus of the Electronics Technology department?",
            "Is Electronics Technology accredited by NTC?"
        ],
        "answer": "The 4-year NTC-accredited Bachelor of Engineering Technology in Electronics aims to train competent technologists and responsible professionals equipped to handle contemporary and emerging technological developments in electronics.",
        "source_url": "https://bbsutsd.edu.pk/departments-list/eset/",
        "citation": "Passages 4, 12, 19",
        "keywords": [
            "Electronics Engineering Technology",
            "ESET",
            "competent technologists",
            "NTC"
        ]
    },
    {
        "id": "BBS-ACAD-005",
        "category": "Academic Programs",
        "sub_category": "Robotics & Artificial Intelligence",
        "target_persona": [
            "prospective_student",
            "parent"
        ],
        "intent": "program_robotics_ai_details",
        "primary_question": "What is the Bachelor of Engineering Technology in Robotics & Artificial Intelligence program?",
        "question_variations": [
            "Does BBS-UTECH offer a degree in Robotics and AI?",
            "What is taught in the Robotics and Artificial Intelligence engineering technology program?",
            "Is Robotics & AI a 4-year degree at BBS-UTECH?"
        ],
        "answer": "The Bachelor of Engineering Technology in Robotics & Artificial Intelligence is a specialized 4-year undergraduate degree integrating Electronics Engineering Technology principles with robotics and AI advancements. It provides in-depth education across both hardware and software facets of intelligent systems, automation, and robotics.",
        "source_url": "https://bbsutsd.edu.pk/departments-list/robotics-artificial-intelligence/",
        "citation": "Passages 1, 16, 23",
        "keywords": [
            "Robotics & Artificial Intelligence",
            "automation",
            "intelligent systems",
            "hardware and software",
            "4-year"
        ]
    },
    {
        "id": "BBS-ACAD-006",
        "category": "Academic Programs",
        "sub_category": "Computer Science",
        "target_persona": [
            "prospective_student",
            "enrolled_student"
        ],
        "intent": "program_cs_details",
        "primary_question": "What are the features of the Bachelor of Science (BS) in Computer Science at BBS-UTECH?",
        "question_variations": [
            "Does BBS-UTECH offer BS Computer Science?",
            "What cutting-edge areas are covered in BS CS?",
            "Is the BS CS curriculum aligned with HEC guidelines?"
        ],
        "answer": "The BS in Computer Science is designed in compliance with HEC and NTC guidelines. It equips students to administer modern technologies including Big Data, Internet of Things (IoT), and virtualization. Taught by faculty graduated from top-ranked national and international universities, the department fosters active participation in national/international co-curricular activities.",
        "source_url": "https://bbsutsd.edu.pk/departments-list/cs/",
        "citation": "Passages 1, 18, 25",
        "keywords": [
            "Computer Science",
            "BS CS",
            "Big Data",
            "IoT",
            "virtualization",
            "HEC",
            "NTC"
        ]
    },
    {
        "id": "BBS-ACAD-007",
        "category": "Academic Programs",
        "sub_category": "Artificial Intelligence",
        "target_persona": [
            "prospective_student",
            "parent"
        ],
        "intent": "program_ai_details",
        "primary_question": "What is taught in the Bachelor of Science (BS) in Artificial Intelligence?",
        "question_variations": [
            "Does BBS-UTECH have a BS AI degree?",
            "What topics are included in BS Artificial Intelligence?",
            "How long is the BS AI program at BBS-UTECH?"
        ],
        "answer": "The BS in Artificial Intelligence is a four-year degree teaching students to design, develop, and optimize software solutions utilizing state-of-the-art AI techniques. Students work with data, computer vision, language processing, and logic to build smart applications, engaging with specialized faculty, research labs, and industry partners.",
        "source_url": "https://bbsutsd.edu.pk/departments-list/artificial-intelligence/",
        "citation": "Passages 1, 17, 24",
        "keywords": [
            "Artificial Intelligence",
            "BS AI",
            "computer vision",
            "language processing",
            "data",
            "logic"
        ]
    },
    {
        "id": "BBS-ACAD-008",
        "category": "Academic Programs",
        "sub_category": "Physics",
        "target_persona": [
            "prospective_student",
            "parent"
        ],
        "intent": "program_physics_details",
        "primary_question": "When was the BS in Physics program started and what is its structure?",
        "question_variations": [
            "Does BBS-UTECH offer a degree in Physics?",
            "Which department offers the BS Physics degree?",
            "How many semesters is the BS Physics program at BBS-UTECH?"
        ],
        "answer": "The Bachelor of Science (BS) in Physics was introduced by the Department of Basic Sciences and Related Studies (BSRS) starting with the 2024 batch. It is a 4-year (8-semester) undergraduate program focused on foundational physics, scientific inquiry, critical thinking, and quantitative reasoning.",
        "source_url": "https://bbsutsd.edu.pk/departments-list/physics/",
        "citation": "Passages 1, 16, 17, 23, 24",
        "keywords": [
            "Physics",
            "BS Physics",
            "BSRS",
            "2024 batch",
            "8 semesters",
            "4-year"
        ]
    },
    {
        "id": "BBS-ACAD-009",
        "category": "Academic Programs",
        "sub_category": "English",
        "target_persona": [
            "prospective_student",
            "parent"
        ],
        "intent": "program_english_details",
        "primary_question": "What does the Bachelor of Science (BS) in English program focus on?",
        "question_variations": [
            "Does BBS-UTECH offer a BS English degree?",
            "What skills are taught in the English department?",
            "Is literature and linguistics offered at BBS-UTECH?"
        ],
        "answer": "The BS in English program aims to cultivate strong verbal and written communication competencies, providing comprehensive academic training in the fields of literature and linguistics.",
        "source_url": "https://bbsutsd.edu.pk/departments-list/eng/",
        "citation": "Passages 1, 12, 19, 26",
        "keywords": [
            "English",
            "BS English",
            "literature",
            "linguistics",
            "communication skills"
        ]
    },
    {
        "id": "BBS-ACAD-010",
        "category": "Academic Programs",
        "sub_category": "Diploma & Skill Courses",
        "target_persona": [
            "prospective_student",
            "parent",
            "matric_student"
        ],
        "intent": "dae_and_vocational_courses",
        "primary_question": "Does BBS-UTECH offer DAE diplomas and short vocational courses?",
        "question_variations": [
            "Can I apply for DAE at BBS-UTECH after Matriculation?",
            "How long is the DAE program at BBS-UTECH?",
            "Does BBS-UTECH have short skill training courses?",
            "Where can I find the DAE prospectus?"
        ],
        "answer": "Yes. BBS-UTECH offers a 3-year Diploma of Associate Engineering (DAE) program post-Matriculation. In addition, it offers 6-month short courses in various trades to equip youth with marketable vocational skills for employment and entrepreneurship. The DAE prospectus is accessible online via Google Drive.",
        "source_url": "https://drive.google.com/file/d/1Sk74sHLiVkuf0GNpUATudAM4HtdtX7NK/view",
        "citation": "Passages 1, 4",
        "keywords": [
            "DAE",
            "Diploma of Associate Engineer",
            "3-year",
            "short courses",
            "6 months",
            "trades",
            "Matric"
        ]
    },
    {
        "id": "BBS-ACAD-011",
        "category": "Academic Programs",
        "sub_category": "Postgraduate Studies (MS)",
        "target_persona": [
            "prospective_student",
            "graduate_applicant"
        ],
        "intent": "postgraduate_masters_details",
        "primary_question": "Does BBS-UTECH offer Master of Science (MS) / Postgraduate programs?",
        "question_variations": [
            "Can I apply for MS programs at BBS-UTECH?",
            "Where can I find the PGS Master's prospectus?",
            "Which directorate oversees MS programs?"
        ],
        "answer": "Yes, BBS-UTECH offers MS and postgraduate studies overseen by the Directorate of Postgraduate Studies (PGS). Admissions are announced for MS programs in conjunction with undergraduate intakes, and the PGS Prospectus is available as a dedicated PDF download.",
        "source_url": "https://bbsutsd.edu.pk/media/3xepjmen/pgs-prospectus-final-updated-13-09-2024.pdf",
        "citation": "Passages 1, 8, 10",
        "keywords": [
            "MS",
            "Masters",
            "Directorate of PGS",
            "Postgraduate Studies",
            "Prospectus"
        ]
    },
    {
        "id": "BBS-ADM-001",
        "category": "Admissions",
        "sub_category": "Online Portal",
        "target_persona": [
            "prospective_student",
            "parent"
        ],
        "intent": "apply_online_admissions",
        "primary_question": "How and where do I apply online for BBS-UTECH admissions?",
        "question_variations": [
            "What is the online admission website URL?",
            "Where can I submit my admission application form?",
            "How to apply online for BS/BETECH Session 2026-27?"
        ],
        "answer": "Prospective applicants can submit their online admission forms through the official BBS-UTECH admissions portal at https://admissions.bbsutsd.edu.pk/.",
        "source_url": "https://admissions.bbsutsd.edu.pk/",
        "citation": "Passages 1, 2, 32",
        "keywords": [
            "apply online",
            "admission portal",
            "admissions.bbsutsd.edu.pk",
            "application form"
        ]
    },
    {
        "id": "BBS-ADM-002",
        "category": "Admissions",
        "sub_category": "Prospectus Download",
        "target_persona": [
            "prospective_student",
            "parent"
        ],
        "intent": "download_bs_prospectus",
        "primary_question": "Where can I download the Bachelor Prospectus for Session 2026-27?",
        "question_variations": [
            "How can I get the BS/BET Prospectus 26-27 PDF?",
            "Where is the undergraduate prospectus link?",
            "Can I view the prospectus online?"
        ],
        "answer": "The official BS/BET Prospectus for Session 2026-27 can be downloaded directly from the university's media repository at: https://bbsutsd.edu.pk/media/ue0briqj/bachelor-prospect-session-2026-27.pdf.",
        "source_url": "https://bbsutsd.edu.pk/media/ue0briqj/bachelor-prospect-session-2026-27.pdf",
        "citation": "Passage 1",
        "keywords": [
            "Prospectus",
            "Session 2026-27",
            "BS",
            "BET",
            "PDF download"
        ]
    },
    {
        "id": "BBS-ADM-003",
        "category": "Admissions",
        "sub_category": "Entry Test Sample Paper",
        "target_persona": [
            "prospective_student"
        ],
        "intent": "sample_paper_pattern_test",
        "primary_question": "Where can I find the Entry Test Sample Paper Pattern for BS and BET programs?",
        "question_variations": [
            "What is the pattern of the entry test at BBS-UTECH?",
            "Is there a sample test paper available for BBS-UTECH admissions?",
            "Where can I download the sample paper pattern for BS/B.E Tech?"
        ],
        "answer": "The official Sample Paper Pattern for admissions in BS and B.E Tech is available in PDF format at: https://bbsutsd.edu.pk/media/pwajhc4z/sample-test-paper-pattren.pdf.",
        "source_url": "https://bbsutsd.edu.pk/media/pwajhc4z/sample-test-paper-pattren.pdf",
        "citation": "Passages 6, 8, 11",
        "keywords": [
            "Sample Paper Pattern",
            "Entry Test",
            "BS",
            "B.E Tech",
            "PDF"
        ]
    },
    {
        "id": "BBS-ADM-004",
        "category": "Admissions",
        "sub_category": "Admit Cards & Test Timing",
        "target_persona": [
            "prospective_student"
        ],
        "intent": "phase_2_admit_cards_shift_timings",
        "primary_question": "Where can applicants check their Phase-2 entry test seat numbers, shifts, and timings?",
        "question_variations": [
            "Where is the Phase-2 shift-wise admission test seat list?",
            "How do I find my seat number and timing for Session 2026-27 Bachelor test?",
            "Download link for Phase 2 admit cards BBS-UTECH."
        ],
        "answer": "The Phase-2 shift-wise admission test seat numbers and timings for Session 2026-27 Bachelor programs are published in the official admit list PDF at: https://bbsutsd.edu.pk/media/jh1my3fk/admit-cards-p-2-26-27.pdf.",
        "source_url": "https://bbsutsd.edu.pk/media/jh1my3fk/admit-cards-p-2-26-27.pdf",
        "citation": "Passages 2, 7, 9, 32",
        "keywords": [
            "Phase-2",
            "Admit Cards",
            "Seat Number",
            "Timing",
            "Shift-wise",
            "Session 2026-27"
        ]
    },
    {
        "id": "BBS-ADM-005",
        "category": "Admissions",
        "sub_category": "Test Postponement Notice",
        "target_persona": [
            "prospective_student",
            "parent"
        ],
        "intent": "entry_test_postponement_notice",
        "primary_question": "What is the status of the Bachelor's Entry Test scheduled for October 6, 2026?",
        "question_variations": [
            "Is the BBS-UTECH entry test on 6 Oct 2026 postponed?",
            "Has the entry test date been changed?",
            "Notice regarding Bachelor Entry test 6th October 2026."
        ],
        "answer": "According to the official announcement published on the portal, the BBS-UTECH Bachelor's Entry Test scheduled for October 6, 2026, has been officially postponed.",
        "source_url": "https://bbsutsd.edu.pk/news-events/entry-test-scheduled-on-6th-oct-2026-is-postponed/",
        "citation": "Passage 26",
        "keywords": [
            "Entry Test",
            "Postponed",
            "6th Oct 2026",
            "Bachelor Entry Test"
        ]
    },
    {
        "id": "BBS-ADM-006",
        "category": "Admissions",
        "sub_category": "Eligibility & Merit Lists",
        "target_persona": [
            "prospective_student",
            "parent"
        ],
        "intent": "merit_lists_and_eligibility",
        "primary_question": "Where can candidates view eligibility criteria and admission merit lists?",
        "question_variations": [
            "Where are BBS-UTECH merit lists displayed?",
            "How do I view eligibility criteria for BET and BS?",
            "Where can I find important admission dates?"
        ],
        "answer": "Eligibility criteria, important dates, and merit lists are posted in the admissions announcements section: Merit Lists at https://bbsutsd.edu.pk/admissions-announcements/#MeritList, Eligibility Criteria at https://bbsutsd.edu.pk/admissions-announcements/#EligibilityCriteria, and Dates at https://bbsutsd.edu.pk/admissions-announcements/#Dates.",
        "source_url": "https://bbsutsd.edu.pk/admissions-announcements/",
        "citation": "Passages 1, 2",
        "keywords": [
            "Merit List",
            "Eligibility Criteria",
            "Important Dates",
            "Admissions Announcements"
        ]
    },
    {
        "id": "BBS-STU-001",
        "category": "Student Services",
        "sub_category": "MIS Student Portal",
        "target_persona": [
            "enrolled_student"
        ],
        "intent": "student_portal_mis",
        "primary_question": "Where can currently enrolled students access their MIS portal?",
        "question_variations": [
            "What is the student portal URL?",
            "How do I access BBS-UTECH MIS?",
            "Where do I log in for student course registration and grades?"
        ],
        "answer": "Enrolled students can log in to the Management Information System (MIS) portal at: https://bbsutsd.edu.pk/mis/.",
        "source_url": "https://bbsutsd.edu.pk/mis/",
        "citation": "Passage 32",
        "keywords": [
            "MIS",
            "student portal",
            "login",
            "grades",
            "course registration"
        ]
    },
    {
        "id": "BBS-STU-002",
        "category": "Student Services",
        "sub_category": "Student Affairs Grievance Portal",
        "target_persona": [
            "enrolled_student"
        ],
        "intent": "student_affairs_complaints",
        "primary_question": "How can students submit queries or complaints to the Student Affairs Department?",
        "question_variations": [
            "Where is the Student Affairs portal link?",
            "How to file a student complaint or request?",
            "Online form for BBS-UTECH student affairs."
        ],
        "answer": "Students can submit inquiries, concerns, or requests online via the official Student Affairs Portal form at: https://forms.gle/69kbXo4t3G1tLiKw9.",
        "source_url": "https://forms.gle/69kbXo4t3G1tLiKw9",
        "citation": "Passage 32",
        "keywords": [
            "Student Affairs",
            "portal",
            "grievance",
            "complaint",
            "online form"
        ]
    },
    {
        "id": "BBS-STU-003",
        "category": "Student Services",
        "sub_category": "QEC Student Feedback Portal",
        "target_persona": [
            "enrolled_student",
            "faculty"
        ],
        "intent": "qec_feedback_evaluations",
        "primary_question": "Where can students complete course and teacher evaluations?",
        "question_variations": [
            "What is the link for QEC student feedback?",
            "How do students provide feedback on teachers and courses?",
            "Where is the Quality Enhancement Cell portal?"
        ],
        "answer": "Students can provide evaluations and feedback through the official QEC Student Feedback Portal at: http://qec.bbsutsd.edu.pk/.",
        "source_url": "http://qec.bbsutsd.edu.pk/",
        "citation": "Passage 32",
        "keywords": [
            "QEC",
            "Student Feedback Portal",
            "teacher evaluation",
            "course feedback"
        ]
    },
    {
        "id": "BBS-STU-004",
        "category": "Facilities",
        "sub_category": "Transport & Bus Routes",
        "target_persona": [
            "enrolled_student",
            "prospective_student",
            "parent"
        ],
        "intent": "transport_schedule_and_points",
        "primary_question": "Where can I view the university bus routes and point timings?",
        "question_variations": [
            "Does BBS-UTECH provide transport facilities?",
            "What are the timings and routes of student buses?",
            "Where to download the transport point schedule?"
        ],
        "answer": "BBS-UTECH provides transport facilities. The route details and timing schedules can be downloaded from: https://bbsutsd.edu.pk/media/u3hfgbsy/time-and-routes-of-buses-oct-2025.pdf and https://bbsutsd.edu.pk/media/vgjdvj1d/all-points-timing-schedule-sept-2024.pdf.",
        "source_url": "https://bbsutsd.edu.pk/facilities/transport/",
        "citation": "Passages 1, 6, 9, 11, 32",
        "keywords": [
            "Transport",
            "buses",
            "routes",
            "points",
            "timing schedule"
        ]
    },
    {
        "id": "BBS-STU-005",
        "category": "Facilities",
        "sub_category": "Hostel & Accommodation",
        "target_persona": [
            "prospective_student",
            "enrolled_student",
            "parent"
        ],
        "intent": "hostel_facility",
        "primary_question": "Does BBS-UTECH have hostel facilities?",
        "question_variations": [
            "Is on-campus accommodation available at BBS-UTECH?",
            "Where can I find details about BBS-UTECH hostels?",
            "Hostel facilities for out-of-city students."
        ],
        "answer": "Yes, BBS-UTECH provides on-campus hostel facilities for students. Details can be found on the official facilities page: https://bbsutsd.edu.pk/facilities/hostel/.",
        "source_url": "https://bbsutsd.edu.pk/facilities/hostel/",
        "citation": "Passage 1",
        "keywords": [
            "Hostel",
            "accommodation",
            "facilities",
            "rooms"
        ]
    },
    {
        "id": "BBS-STU-006",
        "category": "Facilities",
        "sub_category": "Digital Library",
        "target_persona": [
            "enrolled_student",
            "faculty",
            "researcher"
        ],
        "intent": "hec_digital_library_access",
        "primary_question": "How do students and faculty access the HEC Digital Library?",
        "question_variations": [
            "Where can I access research papers and journals at BBS-UTECH?",
            "What is the URL for the BBS-UTECH Digital Library?",
            "Does BBS-UTECH have access to the HEC National Digital Library?"
        ],
        "answer": "BBS-UTECH students and faculty can access thousands of peer-reviewed journals, databases, and e-books through the official HEC Digital Library portal at: http://www.digitallibrary.edu.pk/bbsutsd-khairpur-sindh.html.",
        "source_url": "http://www.digitallibrary.edu.pk/bbsutsd-khairpur-sindh.html",
        "citation": "Passage 32",
        "keywords": [
            "Digital Library",
            "HEC",
            "journals",
            "e-books",
            "research articles"
        ]
    },
    {
        "id": "BBS-STU-007",
        "category": "Facilities & Environment",
        "sub_category": "Air Quality Index (AQI)",
        "target_persona": [
            "all",
            "student"
        ],
        "intent": "air_quality_monitoring",
        "primary_question": "Does BBS-UTECH monitor campus environmental air quality?",
        "question_variations": [
            "Where can I check the campus Air Quality Index (AQI)?",
            "Does BBS-UTECH have an AQI portal?",
            "Environmental monitoring at BBS-UTECH."
        ],
        "answer": "Yes, BBS-UTECH operates a live campus environmental portal for monitoring the Air Quality Index at: https://aqi.bbsutsd.edu.pk/.",
        "source_url": "https://aqi.bbsutsd.edu.pk/",
        "citation": "Passage 32",
        "keywords": [
            "AQI",
            "Air Quality Index",
            "environment",
            "monitoring"
        ]
    },
    {
        "id": "BBS-POL-001",
        "category": "Policies",
        "sub_category": "Sexual Harassment Policy",
        "target_persona": [
            "student",
            "faculty",
            "staff",
            "parent"
        ],
        "intent": "policy_sexual_harassment",
        "primary_question": "Where can I read the official Sexual Harassment Policy of BBS-UTECH?",
        "question_variations": [
            "Does BBS-UTECH have an anti-harassment policy?",
            "When was the BBS-UTECH Sexual Harassment Policy issued?",
            "Where can I download the Sexual Harassment Policy PDF?"
        ],
        "answer": "The official Sexual Harassment Policy notification of BBS-UTECH (notified on June 10, 2025) is available for download at: https://bbsutsd.edu.pk/media/d1dnphzm/sexual-harassment-policy.pdf.",
        "source_url": "https://bbsutsd.edu.pk/media/d1dnphzm/sexual-harassment-policy.pdf",
        "citation": "Passages 5, 8, 10",
        "keywords": [
            "Sexual Harassment Policy",
            "June 10 2025",
            "protection",
            "rules",
            "PDF"
        ]
    },
    {
        "id": "BBS-POL-002",
        "category": "Policies",
        "sub_category": "Environment, Health and Safety (EHS)",
        "target_persona": [
            "student",
            "faculty",
            "staff"
        ],
        "intent": "policy_ehs_guidelines",
        "primary_question": "What is the Environment, Health and Safety (EHS) Policy of BBS-UTECH?",
        "question_variations": [
            "Does BBS-UTECH have safety guidelines?",
            "When was the EHS policy notified?",
            "Where can I view the EHS notification?"
        ],
        "answer": "The Environment, Health and Safety (EHS) Policy was notified on June 1, 2023, outlining health, safety, and environmental standards across university premises and labs. The notification can be accessed at: https://bbsutsd.edu.pk/media/j0djxnnu/whatsapp-image-2023-05-29-at-11543-pm.jpeg.",
        "source_url": "https://bbsutsd.edu.pk/media/j0djxnnu/whatsapp-image-2023-05-29-at-11543-pm.jpeg",
        "citation": "Passages 6, 9, 11",
        "keywords": [
            "EHS",
            "Environment Health and Safety",
            "June 1 2023",
            "lab safety",
            "guidelines"
        ]
    },
    {
        "id": "BBS-POL-003",
        "category": "Policies",
        "sub_category": "University Quality Policy",
        "target_persona": [
            "student",
            "faculty",
            "staff"
        ],
        "intent": "policy_quality_assurance",
        "primary_question": "What is the University Quality Policy issued by QEC?",
        "question_variations": [
            "Where is the QEC University Quality Policy notification?",
            "When was the BBS-UTECH Quality Policy issued?"
        ],
        "answer": "The official QEC Notification regarding the University Quality Policy was issued on May 13, 2024, accessible at: https://bbsutsd.edu.pk/media/miuhkgs3/0415-qec-notification-university-quality-policy.pdf.",
        "source_url": "https://bbsutsd.edu.pk/media/miuhkgs3/0415-qec-notification-university-quality-policy.pdf",
        "citation": "Passages 6, 8, 11",
        "keywords": [
            "Quality Policy",
            "QEC",
            "13 May 2024",
            "accreditation standards"
        ]
    },
    {
        "id": "BBS-POL-004",
        "category": "Governance",
        "sub_category": "Right to Information (RTI)",
        "target_persona": [
            "citizen",
            "student",
            "faculty"
        ],
        "intent": "focal_person_rti",
        "primary_question": "Who is the focal person for the Right to Information Act at BBS-UTECH?",
        "question_variations": [
            "Does BBS-UTECH have an RTI focal person?",
            "Where is the notification for the Right to Information Act focal person?"
        ],
        "answer": "BBS-UTECH notified its Focal Person under the Right to Information Act on September 4, 2026. The official notification document can be viewed at: https://bbsutsd.edu.pk/media/dfyjmhhw/camscanner-09-09-2026-0943.pdf.",
        "source_url": "https://bbsutsd.edu.pk/media/dfyjmhhw/camscanner-09-09-2026-0943.pdf",
        "citation": "Passages 7, 9",
        "keywords": [
            "RTI",
            "Right to Information",
            "Focal Person",
            "4 Sep 2026"
        ]
    },
    {
        "id": "BBS-LNK-001",
        "category": "Collaborations & MoUs",
        "sub_category": "International MoU - China",
        "target_persona": [
            "prospective_student",
            "faculty",
            "researcher"
        ],
        "intent": "mou_ycvtc_china",
        "primary_question": "What is the MoU between BBS-UTECH and Yunnan College (China)?",
        "question_variations": [
            "Does BBS-UTECH have international partnerships with China?",
            "Who signed the MoU with Yunnan Communications Vocational and Technical College?",
            "What is the objective of the YCVTC China agreement?"
        ],
        "answer": "BBS-UTECH entered into an MoU with Yunnan Communications, Vocational and Technical College (YCVTC), China, signed by Vice Chancellor Prof. Dr. Rasool Bux Mahar and YCVTC Vice President Prof. Zhao YiJin. The collaboration leverages resources and technical expertise from both institutions to promote regional vocational and technical education.",
        "source_url": "https://bbsutsd.edu.pk/news-events/mou-with-yunnan-communications-vocational-and-technical-college-china/",
        "citation": "Passages 28, 30, 32",
        "keywords": [
            "MoU",
            "Yunnan Communications",
            "YCVTC",
            "China",
            "Prof. Zhao YiJin",
            "Prof. Dr. Rasool Bux Mahar"
        ]
    },
    {
        "id": "BBS-LNK-002",
        "category": "Collaborations & MoUs",
        "sub_category": "Industrial MoU - PMTF Karachi",
        "target_persona": [
            "prospective_student",
            "enrolled_student",
            "industry"
        ],
        "intent": "mou_pmtf_karachi",
        "primary_question": "What is the agreement between BBS-UTECH and Pakistan Machine Tool Factory (PMTF)?",
        "question_variations": [
            "Did BBS-UTECH sign an MoU with PMTF Karachi?",
            "When was the MoU with Pakistan Machine Tool Factory signed?"
        ],
        "answer": "BBS-UTECH partnered with the Pakistan Machine Tool Factory (PMTF), Karachi, by signing an MoU on August 31, 2023, to facilitate industrial linkages, practical skill training, and technical cooperation.",
        "source_url": "https://bbsutsd.edu.pk/news-events/mou-with-pakistan-machine-tool-factory-pmtf/",
        "citation": "Passages 29, 31",
        "keywords": [
            "PMTF",
            "Pakistan Machine Tool Factory",
            "Karachi",
            "August 31 2023",
            "MoU"
        ]
    },
    {
        "id": "BBS-LNK-003",
        "category": "Collaborations & MoUs",
        "sub_category": "Economic Zone MoU - Suntang Technology",
        "target_persona": [
            "prospective_student",
            "enrolled_student",
            "industry"
        ],
        "intent": "mou_suntang_ksez",
        "primary_question": "What is the partnership with Suntang Technology at Khairpur Special Economic Zone?",
        "question_variations": [
            "Does BBS-UTECH collaborate with industries in KSEZ?",
            "What MoU was signed with Suntang Technology (Pvt) Limited?"
        ],
        "answer": "BBS-UTECH signed an MoU with Suntang Technology (Pvt) Limited, located in the Khairpur Special Economic Zone (KSEZ), to foster local industry collaboration, technology transfer, and student internship pathways.",
        "source_url": "https://bbsutsd.edu.pk/news-events/mou-among-bbsutsd-and-suntang-technology/",
        "citation": "Passages 29, 31",
        "keywords": [
            "Suntang Technology",
            "KSEZ",
            "Khairpur Special Economic Zone",
            "MoU",
            "internships"
        ]
    },
    {
        "id": "BBS-LNK-004",
        "category": "Collaborations & MoUs",
        "sub_category": "Academic MoU - MNS-UET Multan",
        "target_persona": [
            "student",
            "faculty"
        ],
        "intent": "mou_mns_uet_multan",
        "primary_question": "What is the MoU between BBS-UTECH and MNS-UET Multan?",
        "question_variations": [
            "Did BBS-UTECH sign an agreement with Mohammad Nawaz Sharif UET Multan?",
            "What academic collaborations exist with engineering universities in Punjab?"
        ],
        "answer": "An academic MoU was executed between the Vice Chancellor of BBS-UTECH and the Vice Chancellor of Mohammad Nawaz Sharif University of Engineering and Technology (MNS-UET), Multan, to facilitate inter-university academic and research cooperation.",
        "source_url": "https://bbsutsd.edu.pk/news-events/mou-with-m-nawaz-sharif-university-of-engineering-and-technology-multan/",
        "citation": "Passages 29, 30, 31",
        "keywords": [
            "MNS-UET",
            "Multan",
            "Mohammad Nawaz Sharif UET",
            "MoU",
            "academic collaboration"
        ]
    },
    {
        "id": "BBS-LNK-005",
        "category": "Conferences & Events",
        "sub_category": "International Conferences (IMCEET & ICCCES)",
        "target_persona": [
            "researcher",
            "faculty",
            "student"
        ],
        "intent": "conferences_imceet_iccces",
        "primary_question": "What international academic conferences does BBS-UTECH host?",
        "question_variations": [
            "What is IMCEET?",
            "What is ICCCES?",
            "When is the 4th IMCEET conference being held at BBS-UTECH?"
        ],
        "answer": "BBS-UTECH hosts major international research conferences including the International Multidisciplinary Conference on Emerging Trends in Engineering Technology (IMCEET - 2023, 2024, 2025, with 4th IMCEET starting May 13, 2026) and the International Conference on Computing, Communication, Electrical & Smart Systems (ICCCES'24 and ICCCES'26).",
        "source_url": "https://bbsutsd.edu.pk/iccces26/",
        "citation": "Passages 1, 27",
        "keywords": [
            "IMCEET",
            "ICCCES",
            "4th IMCEET",
            "ICCCES'26",
            "conferences",
            "engineering technology"
        ]
    },
    {
        "id": "BBS-CNT-001",
        "category": "Contact & Logistics",
        "sub_category": "Address & Office Hours",
        "target_persona": [
            "all",
            "visitor",
            "parent"
        ],
        "intent": "campus_location_and_timings",
        "primary_question": "What is the physical address, email, phone number, and working hours of BBS-UTECH?",
        "question_variations": [
            "How do I contact BBS-UTECH?",
            "What are the office hours of BBS-UTECH?",
            "What is the official phone number and email of BBS-UTECH?",
            "What is the postal code of BBS-UTECH Khairpur Mirs?"
        ],
        "answer": "Address: The Benazir Bhutto Shaheed University of Technology and Skill Development, Khairpur Mirs, 66020, Sindh, Pakistan. Telephone: +92-243-9280168. Email: info@bbsutsd.edu.pk. Office Working Hours: Monday to Friday, 08:30 am to 03:30 pm.",
        "source_url": "https://bbsutsd.edu.pk/contact/",
        "citation": "Passages 1, 32",
        "keywords": [
            "contact",
            "+92-243-9280168",
            "info@bbsutsd.edu.pk",
            "66020",
            "08:30 am to 03:30 pm",
            "address"
        ]
    },
    {
        "id": "BBS-CNT-002",
        "category": "Careers & Employment",
        "sub_category": "Jobs & ATS Test Criteria",
        "target_persona": [
            "job_applicant",
            "public"
        ],
        "intent": "careers_and_test_criteria",
        "primary_question": "Where can job seekers find career vacancies and testing criteria at BBS-UTECH?",
        "question_variations": [
            "Does BBS-UTECH post job openings online?",
            "Where is the careers page for BBS-UTECH?",
            "Where can I find ATS test criteria for university jobs?"
        ],
        "answer": "Career opportunities and job vacancies are published on the official Careers portal at https://bbsutsd.edu.pk/careers/. Position-specific ATS testing criteria documents (such as the test held on 19/07/2026) are uploaded to: https://bbsutsd.edu.pk/media/qu4oixgd/ats-test-criteria-bbs-utech-khairpur-test-held-on-19072026.pdf.",
        "source_url": "https://bbsutsd.edu.pk/careers/",
        "citation": "Passages 1, 7, 10, 32",
        "keywords": [
            "careers",
            "jobs",
            "ATS test criteria",
            "vacancies",
            "recruitment"
        ]
    },
    {
        "id": "BBS-CNT-003",
        "category": "Administration",
        "sub_category": "Tenders & Procurement",
        "target_persona": [
            "vendor",
            "contractor"
        ],
        "intent": "procurement_tenders",
        "primary_question": "Where are official procurement tenders published by BBS-UTECH?",
        "question_variations": [
            "Where can suppliers find BBS-UTECH tenders?",
            "Link for university procurement and bidding."
        ],
        "answer": "Official procurement notices, tenders, and bidding documents are published on the university's dedicated Tenders portal at: https://bbsutsd.edu.pk/tenders/.",
        "source_url": "https://bbsutsd.edu.pk/tenders/",
        "citation": "Passage 32",
        "keywords": [
            "tenders",
            "procurement",
            "bidding",
            "vendors"
        ]
    }
]


# Quick Lookup Dictionary by Record ID
BBSUTSD_QNA_BY_ID: Dict[str, Dict[str, Any]] = {
    record["id"]: record for record in BBSUTSD_QNA_DATASET
}

# Quick Lookup Dictionary Grouped by Category
BBSUTSD_QNA_BY_CATEGORY: Dict[str, List[Dict[str, Any]]] = {}
for record in BBSUTSD_QNA_DATASET:
    cat = record["category"]
    if cat not in BBSUTSD_QNA_BY_CATEGORY:
        BBSUTSD_QNA_BY_CATEGORY[cat] = []
    BBSUTSD_QNA_BY_CATEGORY[cat].append(record)

# Search & Retrieval Helper Functions
def get_record_by_id(record_id: str) -> Optional[Dict[str, Any]]:
    """Retrieve exact record by its unique ID."""
    return BBSUTSD_QNA_BY_ID.get(record_id)

def get_records_by_category(category: str) -> List[Dict[str, Any]]:
    """Retrieve all records matching a specific academic or administrative category."""
    return BBSUTSD_QNA_BY_CATEGORY.get(category, [])

def filter_by_persona(persona: str) -> List[Dict[str, Any]]:
    """Filter records by target user persona (e.g. 'prospective_student', 'parent', 'enrolled_student')."""
    return [
        record for record in BBSUTSD_QNA_DATASET
        if persona in record.get("target_persona", []) or "all" in record.get("target_persona", [])
    ]

def keyword_search(query: str) -> List[Dict[str, Any]]:
    """Simple keyword matching across questions, answers, and tags."""
    query_lower = query.lower()
    matches = []
    for record in BBSUTSD_QNA_DATASET:
        in_question = any(query_lower in q.lower() for q in [record["primary_question"]] + record.get("question_variations", []))
        in_answer = query_lower in record["answer"].lower()
        in_keywords = any(query_lower in kw.lower() for kw in record.get("keywords", []))
        if in_question or in_answer or in_keywords:
            matches.append(record)
    return matches

if __name__ == "__main__":
    print(f"Loaded BBSUTSD Dataset: {len(BBSUTSD_QNA_DATASET)} records across {len(BBSUTSD_QNA_BY_CATEGORY)} categories.")
    sample = get_record_by_id("BBS-ADM-001")
    if sample:
        print(f"Sample Record [BBS-ADM-001]: {sample['primary_question']}")
        print(f"Source URL: {sample['source_url']}")
