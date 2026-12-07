-- Paper II (General Studies & General English) of the APSC AM exam, added 7 Dec 2026.
INSERT INTO subject(name, slug, sort_order, in_syllabus) VALUES ('Paper II: General Studies', 'general-studies', 12, TRUE)
ON CONFLICT (slug) DO NOTHING;
