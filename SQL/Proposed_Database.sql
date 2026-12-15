-- Independent fictional example (SQLite); not the client database.
PRAGMA foreign_keys = ON;
CREATE TABLE company (company_id INTEGER PRIMARY KEY, stage TEXT NOT NULL);
CREATE TABLE prospect (prospect_id TEXT PRIMARY KEY, company_id INTEGER REFERENCES company(company_id), role TEXT NOT NULL);
CREATE TABLE outreach (prospect_id TEXT PRIMARY KEY REFERENCES prospect(prospect_id), connected INTEGER CHECK(connected IN (0,1)), messaged INTEGER CHECK(messaged BETWEEN 0 AND connected), replied INTEGER CHECK(replied BETWEEN 0 AND messaged), meeting_booked INTEGER CHECK(meeting_booked BETWEEN 0 AND replied));
INSERT INTO company VALUES (1,'Established'),(2,'Early');
INSERT INTO prospect VALUES ('DEMO01',1,'Director'),('DEMO02',2,'Founder');
INSERT INTO outreach VALUES ('DEMO01',1,1,1,1),('DEMO02',1,1,0,0);
SELECT c.stage, COUNT(*) AS prospects, SUM(o.replied) AS replies, SUM(o.meeting_booked) AS meetings
FROM company c JOIN prospect p ON c.company_id=p.company_id JOIN outreach o ON p.prospect_id=o.prospect_id GROUP BY c.stage;
