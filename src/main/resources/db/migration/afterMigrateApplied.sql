-- Flyway callback: runs after a migrate that applied at least one migration (every deploy that changed content
-- or the schema). Rebuilds the search index from the current content. See V19__search.sql.
SELECT rebuild_search_index();
