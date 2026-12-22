Make a landing page for Restore, a developer tool that checks your Postgres backups actually work.
Facts: every night it restores your latest backup into a throwaway database, runs your checks (row counts, a query you write, schema diff) and tells you if it failed and why. Works with pg_dump files, WAL-G and pgBackRest on S3 or GCS. Runs in your own cloud account, so data never leaves it. Set up with one YAML file. Free for one database, $29 per database a month after that. Made by three people. No customers to quote yet.
The goal is sign-ups for the free plan.
