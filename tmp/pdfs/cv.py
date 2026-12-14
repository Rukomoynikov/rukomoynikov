from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics as m
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.utils import simpleSplit
for f,s in [('R',''),('B',' Bold')]:m.registerFont(TTFont(f,'/System/Library/Fonts/Supplemental/Arial'+s+'.ttf'))
role='Software Engineer - Agent Harness and Evals'
name='Max Rukomoynikov'
c=Canvas('output/pdf/Max_Rukomoynikov_Agent_Harness_and_Evals.pdf',pagesize=(595,842))
c.setTitle(name+' | '+role);c.setAuthor(name)
ink='#142941';teal='#006965';grey='#455B70'
def t(a,x=42,z=10.5,f='R',col=ink,url=None,right=False):
 w=m.stringWidth(a,f,z)
 if right:x=553-w
 assert x+w<554,a
 c.setFont(f,z);c.setFillColor(col);c.drawString(x,y,a)
 if url:c.linkURL(url,(x,y-3,x+w,y+z))
def gap(n):
 global y
 y-=n
def sec(a):
 gap(13);t(a.upper(),42,10,'B',teal)
 c.setStrokeColor('#B6CED0');c.line(42,y-6,553,y-6);gap(24)
def head(a,d=''):
 t(a,42,11.6,'B');t(d,z=9.6,col=grey,right=True);gap(17)
def para(a,b=False):
 if b:t('•',43,11,'B',teal)
 for line in simpleSplit(a,'R',10.5,496 if b else 511):
  t(line,56 if b else 42);gap(14)
 gap(3)
def job(a,d,*args):
 head(a,d)
 for s in args:para(s,True)
 gap(7)
def end(i):
 global y
 print(i,y);y=26;t(name+'   /   '+role,z=8.5,col=grey);t(str(i)+' / 2',z=9,col=grey,right=True);c.showPage()
y=784
t(name,42,26,'B');gap(23);t(role,42,15,'B',teal);gap(20)
t('London, UK',z=9.4);t('rukomoynikov@gmail.com',108,9.4,url='mailto:rukomoynikov@gmail.com');t('+44 7507 792326',234,9.4,url='tel:+447507792326')
li='linkedin.com/in/max-rukomoynikov-2a4b0510';t(li,z=9.4,col=teal,url='https://www.'+li+'/',right=True);gap(26)
para('I build tools for testing software and evaluating AI agents. At Worko, I built a Model Context Protocol (MCP) connector for a hiring workflow where agents screen CVs and recruiters approve stage changes. My earlier work includes test frameworks, CI/CD pipelines and a browser tool for running behaviour-driven tests.')
sec('Technical skills')
for a,b in [('Agent evaluation','Agent harnesses, repeated-run evaluations, failure analysis, regression testing, MCP'),('Test automation','RSpec, Capybara, Gherkin, behaviour-driven development (BDD), GitLab CI'),('Engineering','Ruby, Rails, Python, TypeScript, JavaScript, React, PostgreSQL, AWS, Kubernetes')]:
 t(a,42,10,'B');t(b,145,10);gap(16)
sec('Professional experience')
head(role,'Jul 2026 - Present · 6 mos')
t('Independent Projects · Self-employed',42,10,'B',teal);t('London Area, United Kingdom · Remote',z=9.6,col=grey,right=True);gap(18)
para('Improved AI agent harnesses and conducted evaluations to ensure reliability across repeated runs.',True)
para('Focused on failure analysis and regression testing to maintain workflow integrity.',True)
para('Developed independent projects, including gitbiased.com and worko.work, enhancing my technical portfolio.',True)
gap(8)
job('Software Developer (Ruby and JavaScript) | 360insights','Jan 2024 - Present','Refactor Ruby backend services to improve communication between services and strengthen application security.','Improve a critical user workflow with JavaScript and Hotwire. Lead knowledge-sharing sessions for engineers.')
job('Senior Developer | Apply4 Technology','Feb 2022 - Nov 2023','Expanded test coverage in Rails monoliths backed by PostgreSQL and built a CI/CD pipeline to deploy a Python project to AWS.','Helped move a Rails application towards a multi-region architecture and modernised the frontend with JavaScript and ViewComponent.')
job('Full Stack Developer | Independent contracts','Jan 2021 - Jan 2022','Built a browser tool that let test engineers visualise and run BDD scenarios.','Helped companies establish QA teams by setting up test frameworks, CI/CD pipelines and test infrastructure.','Built a CRM for a consumer lender and custom dashboards with Tableau and D3.js. Most projects used Ruby and React.')
job('Backend Ruby Developer | Modus Create','Mar 2020 - Dec 2020','Built Rails services for US university learning applications using React, TypeScript and PostgreSQL. Used Amazon SQS for messaging between microservices and Kubernetes for container orchestration.')
end(1)
y=790
t(name,42,17,'B');t(role,z=10,col=teal,right=True);gap(22)
gap(12);sec('Selected projects')
def project(a,url,s):
 t(a,42,11.6,'B');t(url,z=10,col=teal,url='https://'+url,right=True);gap(17);para(s);gap(12)
project('Worko | AI-assisted applicant tracking','worko.work','Built an applicant tracking system with an MCP connector. Agents compare CVs with role-specific criteria and propose next steps. Recruiters review recommendations, approve stage changes and track candidates in one dashboard.')
project('GitBiased | GitHub analytics','gitbiased.com','Built a dashboard for web, iPhone and iPad that shows failing CI checks, pull requests awaiting review, merge times and DORA metrics across repositories. Teams can share a read-only view with stakeholders.')
project('Chesspoly | Multiplayer chess','chesspoly.com','Built a cross-platform chess variant with private rooms and matchmaking for web, iPhone and iPad.')
head('Ruby libraries')
para('Built Tabled to render tabular data in the console and act_as_api_client to turn existing Ruby classes into API clients.')
sec('Earlier experience')
job('Full Stack Engineer | ETP GPB','Mar 2016 - Feb 2020','Implemented GitLab CI and automated behaviour-driven tests with RSpec, Capybara and Gherkin. Interviewed engineers and helped build the testing team.','Progressed from JavaScript frontend development to full stack work with Rails and PostgreSQL. Worked with React and maintained Vue and jQuery applications.')
for a,d,s in [('Freelance Developer | Independent clients','Feb 2012 - Mar 2016','Built Python and Django applications and conducted business analysis for long-term clients.'),('Project Lead | Media group','Feb 2013 - Aug 2013','Managed banking projects, prototyped web and mobile applications and worked on A/B tests.'),('Web department | Moscow University of Law and Finance','Jul 2010 - Jan 2012','Established a web department of 5 to 15 people. Our team built about 100 websites, including one serving more than 40,000 unique visitors a day.'),('PHP Developer | OMB','Apr 2008 - Jul 2010','Built a medical company’s website, product catalogue and payments functionality using PHP and 1C-Bitrix.')]:
 head(a,d);para(s);gap(9)
sec('Education and professional development')
para('Anthropic · Claude Code in Action · AI Fluency Framework & Foundations (2026)')
para('Moscow Aviation Institute (National Research University)')
para('English (professional working proficiency) · Russian (native or bilingual proficiency)')
end(2);c.save()
