// Role descriptions and skill associations from Max's LinkedIn Experience section.
// `start` and `end` are [year, month]; an `end` of null means the role is current.
export type Job = {
	company: string;
	short?: string;
	role: string;
	start: [number, number];
	end: [number, number] | null;
	highlights: string[];
	tools?: string[];
};

export const experience: Job[] = [
	{
		company: '360insights',
		role: 'Software Developer, Ruby and JavaScript',
		start: [2024, 1],
		end: null,
		highlights: [
			'I develop and refactor Ruby backend services, focusing on how they communicate and how to keep those interactions secure.',
			'I work on both sides of a critical user workflow, changing the Ruby services behind it and the Hotwire and JavaScript interfaces people use.',
			'I lead knowledge-sharing sessions for other engineers.'
		],
		tools: ['Ruby', 'JavaScript', 'Hotwire', 'CI/CD']
	},
	{
		company: 'Apply4 Technology',
		role: 'Senior Developer, Ruby and JavaScript',
		start: [2022, 2],
		end: [2023, 11],
		highlights: [
			'I expanded automated test coverage and reduced technical debt in the PostgreSQL-backed Rails applications used to manage film and event permits.',
			'I helped move a Rails application towards a multi-region architecture and modernised its frontend with JavaScript and ViewComponent.',
			'I built a CI/CD pipeline that deployed a separate Python project to AWS.'
		],
		tools: ['Ruby on Rails', 'PostgreSQL', 'JavaScript', 'ViewComponent', 'Python', 'AWS']
	},
	{
		company: 'Independent contracts',
		role: 'Full-stack Developer, Ruby and React',
		start: [2021, 1],
		end: [2022, 1],
		highlights: [
			'I helped clients establish QA teams, from choosing test frameworks to setting up test infrastructure and CI/CD. My testing work during this period included support for Alfa-Bank.',
			'I built a browser tool that let test engineers visualise behaviour-driven development scenarios and run the tests from the same screen.',
			'I built a CRM for a consumer lending company and created business intelligence dashboards and data visualisations for clients with Tableau and D3.js.'
		],
		tools: ['Ruby', 'React', 'Tableau', 'D3.js', 'Selenium', 'Playwright', 'Java']
	},
	{
		company: 'Modus Create',
		role: 'Backend Ruby Developer · Contract',
		start: [2020, 3],
		end: [2020, 12],
		highlights: [
			'I built Rails backend services for learning applications used by students and instructors at US universities. The applications used PostgreSQL, with React and TypeScript on the frontend.',
			'I worked with Amazon SQS to pass messages between microservices and Kubernetes to run them in containers. I also gained hands-on experience with Elixir.'
		],
		tools: [
			'Ruby on Rails',
			'PostgreSQL',
			'Amazon SQS',
			'Kubernetes',
			'Elixir',
			'React',
			'JavaScript',
			'TypeScript',
			'CI/CD'
		]
	},
	{
		company: 'ETP GPB',
		role: 'Full-stack Engineer',
		start: [2016, 3],
		end: [2020, 2],
		highlights: [
			'I joined as a JavaScript developer and spent about two years responsible for the frontend code across several projects, mostly in Vue and jQuery. My work grew to include React and backend development with Rails and PostgreSQL.',
			'I set up GitLab CI and automated behaviour-driven tests using RSpec, Capybara and Gherkin.',
			'I interviewed engineering candidates and helped establish the testing team and its processes.'
		],
		tools: [
			'JavaScript',
			'Vue',
			'jQuery',
			'React',
			'Node.js',
			'Ruby on Rails',
			'PostgreSQL',
			'GitLab CI',
			'RSpec',
			'Capybara',
			'Gherkin'
		]
	},
	{
		company: 'Freelancing',
		role: 'Freelance Developer',
		start: [2012, 2],
		end: [2016, 3],
		highlights: [
			'I built web applications in Python and Django for long-term clients. On some engagements I also handled business analysis alongside development.'
		],
		tools: ['Python', 'Django']
	},
	{
		company: 'Media group',
		role: 'Project Lead',
		start: [2013, 2],
		end: [2013, 8],
		highlights: [
			'I managed development and used Axure to prototype web and mobile applications, primarily for banking clients. I also worked on A/B tests.'
		],
		tools: ['Axure', 'A/B testing']
	},
	{
		company: 'Moscow University of Law and Finance (MFUA)',
		short: 'MFUA',
		role: 'Web department leadership',
		start: [2010, 7],
		end: [2012, 1],
		highlights: [
			'I set up the university’s web department. The team ranged from 5 to 15 people and together we built about 100 websites.',
			'One of those sites served more than 40,000 unique visitors a day.'
		]
	},
	{
		company: 'OMB',
		role: 'PHP Developer',
		start: [2008, 4],
		end: [2010, 7],
		highlights: [
			'I built the frontend and backend of a medical company’s website in PHP and 1C-Bitrix, including its product catalogue and payment system.',
			'I later worked with a designer and a marketing specialist to integrate an internal portal.'
		],
		tools: ['PHP', '1C-Bitrix']
	}
];

const months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'];

/** "Feb 2022 — Nov 2023", "Jan 2024 — Present" */
export const formatDates = ({ start, end }: Job) => {
	const month = ([year, m]: [number, number]) => `${months[m - 1]} ${year}`;
	return `${month(start)} — ${end ? month(end) : 'Present'}`;
};

/** Compact period for the timeline: "2024 — now", "2016–20", "2013" */
export const formatPeriod = ({ start, end }: Job) => {
	if (!end) return `${start[0]} — now`;
	if (start[0] === end[0]) return `${start[0]}`;
	return `${start[0]}–${String(end[0]).slice(2)}`;
};

export const careerStartYear = Math.min(...experience.map((job) => job.start[0]));
