import os
import subprocess

html_content = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Tejas Patel - Resume</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Alegreya:ital,wght@0,400;0,500;0,600;0,700;0,800;1,400;1,500;1,700&display=swap" rel="stylesheet">
<style>
  @page {
    size: A4 portrait;
    margin: 18mm 18mm 16mm 18mm;
  }
  * {
    box-sizing: border-box;
    margin: 0;
    padding: 0;
  }
  body {
    font-family: 'Alegreya', Georgia, serif;
    color: #1a1a1a;
    font-size: 9.5pt;
    line-height: 1.35;
    background: #fff;
    -webkit-font-smoothing: antialiased;
  }
  a {
    color: inherit;
    text-decoration: none;
  }
  .page {
    page-break-after: always;
    height: 100%;
  }
  .page:last-child {
    page-break-after: avoid;
  }
  
  /* Header */
  .header {
    text-align: center;
    margin-bottom: 14px;
  }
  .header h1 {
    font-size: 26pt;
    font-weight: 800;
    letter-spacing: -0.01em;
    color: #000;
    margin-bottom: 6px;
  }
  .contact-bar {
    display: flex;
    justify-content: center;
    align-items: center;
    gap: 16px;
    font-size: 9.5pt;
    color: #222;
  }
  .contact-item {
    display: inline-flex;
    align-items: center;
    gap: 5px;
  }
  .contact-item svg {
    width: 12px;
    height: 12px;
    fill: currentColor;
    flex-shrink: 0;
  }
  
  /* Section */
  .section {
    margin-bottom: 12px;
  }
  .section-title {
    font-size: 11pt;
    font-weight: 800;
    letter-spacing: 0.06em;
    text-transform: uppercase;
    color: #000;
    border-bottom: 1.5px solid #000;
    padding-bottom: 2px;
    margin-bottom: 8px;
  }
  
  /* Entry */
  .entry {
    margin-bottom: 9px;
  }
  .entry-header {
    display: flex;
    justify-content: space-between;
    align-items: baseline;
  }
  .role-title {
    font-size: 10.5pt;
    font-weight: 700;
    color: #000;
  }
  .entry-date {
    font-size: 9pt;
    color: #111;
    text-align: right;
    white-space: nowrap;
  }
  .sub-header {
    display: flex;
    justify-content: space-between;
    align-items: baseline;
    margin-bottom: 2px;
  }
  .company {
    font-size: 9.5pt;
    font-style: italic;
    color: #111;
  }
  .location {
    font-size: 9pt;
    color: #111;
    text-align: right;
    white-space: nowrap;
  }
  .entry-desc {
    font-size: 9pt;
    color: #222;
    margin-bottom: 3px;
  }
  
  /* Bullets */
  ul.bullets {
    list-style: none;
    padding-left: 0;
  }
  ul.bullets li {
    position: relative;
    padding-left: 14px;
    font-size: 9pt;
    line-height: 1.35;
    margin-bottom: 2.5px;
    color: #222;
  }
  ul.bullets li::before {
    content: "•";
    position: absolute;
    left: 2px;
    font-size: 9pt;
    color: #000;
  }
  
  /* Skills grid */
  .skills-grid {
    display: grid;
    grid-template-columns: 1fr 1fr 1fr;
    gap: 4px 12px;
  }
  .skills-col ul {
    list-style: none;
    padding-left: 0;
  }
  .skills-col li {
    position: relative;
    padding-left: 14px;
    font-size: 9pt;
    line-height: 1.4;
    margin-bottom: 3px;
    color: #222;
  }
  .skills-col li::before {
    content: "•";
    position: absolute;
    left: 2px;
    font-size: 9pt;
    color: #000;
  }
  
  /* Certs grid */
  .certs-grid {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 8px 24px;
  }
  .cert-item {
    margin-bottom: 6px;
  }
  .cert-header {
    display: inline-flex;
    align-items: center;
    gap: 4px;
    font-size: 9.5pt;
    font-weight: 700;
    color: #000;
  }
  .cert-header:hover {
    text-decoration: underline;
  }
  .cert-header svg {
    width: 10px;
    height: 10px;
    stroke: currentColor;
    fill: none;
    stroke-width: 2;
  }
  .cert-name {
    font-size: 9pt;
    color: #222;
    line-height: 1.3;
  }
</style>
</head>
<body>

<!-- PAGE 1 -->
<div class="page">
  <div class="header">
    <h1>Tejas Patel</h1>
    <div class="contact-bar">
      <div class="contact-item">
        <svg viewBox="0 0 24 24"><path d="M12 2C8.13 2 5 5.13 5 9c0 5.25 7 13 7 13s7-7.75 7-13c0-3.87-3.13-7-7-7zm0 9.5a2.5 2.5 0 0 1 0-5 2.5 2.5 0 0 1 0 5z"/></svg>
        <span>20 Meadowglen Place, Scarborough, ON M1G 0A9</span>
      </div>
      <div class="contact-item">
        <svg viewBox="0 0 24 24"><path d="M20 4H4c-1.1 0-1.99.9-1.99 2L2 18c0 1.1.9 2 2 2h16c1.1 0 2-.9 2-2V6c0-1.1-.9-2-2-2zm0 4-8 5-8-5V6l8 5 8-5v2z"/></svg>
        <a href="mailto:tjp083@gmail.com">tjp083@gmail.com</a>
      </div>
      <div class="contact-item">
        <svg viewBox="0 0 24 24"><path d="M6.62 10.79a15.053 15.053 0 0 0 6.59 6.59l2.2-2.2c.27-.27.67-.36 1.02-.24 1.12.37 2.33.57 3.57.57.55 0 1 .45 1 1V20c0 .55-.45 1-1 1-9.39 0-17-7.61-17-17 0-.55.45-1 1-1h3.5c.55 0 1 .45 1 1 0 1.25.2 2.45.57 3.57.11.35.03.74-.25 1.02l-2.2 2.2z"/></svg>
        <a href="tel:4389244116">4389244116</a>
      </div>
    </div>
  </div>

  <div class="section">
    <div class="section-title">Work Experience</div>

    <!-- Software Quality Engineer -->
    <div class="entry">
      <div class="entry-header">
        <span class="role-title">Software Quality Engineer</span>
        <span class="entry-date">10/2026 – present</span>
      </div>
      <div class="sub-header">
        <span class="company">Sun Life Financial</span>
        <span class="location">Toronto, Canada</span>
      </div>
      <div class="entry-desc">Collaborate in a dynamic QA team to drive software quality across enterprise data and financial platforms.</div>
      <ul class="bullets">
        <li>Work with Informatica IDMC software for cloud data integration, ingestion, and management.</li>
        <li>Leverage GitHub Copilot AI, specially orQEstra, for intelligent test generation and test automation acceleration.</li>
        <li>Execute backend data validation, data integrity testing, and complex query validations using PostgreSQL.</li>
        <li>Design and execute automated test suites to ensure robust regression coverage and continuous quality delivery.</li>
      </ul>
    </div>

    <!-- Associate Software Quality Engineer -->
    <div class="entry">
      <div class="entry-header">
        <span class="role-title">Associate Software Quality Engineer</span>
        <span class="entry-date">10/2023 – 10/2026</span>
      </div>
      <div class="sub-header">
        <span class="company">Sun Life Financial (FDM Contractor)</span>
        <span class="location">Toronto, Canada</span>
      </div>
      <div class="entry-desc">Collaborate in a dynamic QA team to ensure software quality across multiple projects.</div>
      <ul class="bullets">
        <li>Perform mainframe testing to validate legacy systems and ensure integration accuracy with modern applications.</li>
        <li>Utilize the TOSCA automation tool to design, develop, and execute automated test cases for regression and functional testing.</li>
        <li>Manage and track test execution and requirements using qTest, ensuring traceability and comprehensive test coverage.</li>
        <li>Actively use JIRA for defect tracking and sprint planning; contribute to daily stand-ups and sprint reviews as part of the Kanban process.</li>
        <li>Work closely with cross-functional teams, including developers, product owners, and business analysts, to align on quality goals and timelines.</li>
      </ul>
    </div>

    <!-- QA Engineer -->
    <div class="entry">
      <div class="entry-header">
        <span class="role-title">QA Engineer</span>
        <span class="entry-date">01/2023 – 10/2023</span>
      </div>
      <div class="sub-header">
        <span class="company">FDM Group</span>
        <span class="location">Toronto, Canada</span>
      </div>
      <div class="entry-desc">Performing automation and manual testing of the Ticketing System to ensure its functionality and usability</div>
      <ul class="bullets">
        <li>Developing automated test scripts using Java and Selenium WebDriver, implementing behavior-driven development (BDD) scenarios using Cucumber, and integrating them with the existing testing framework</li>
        <li>Identifying and documenting defects or issues encountered during testing in the Test Collateral Report</li>
        <li>Working in an Agile development environment using the Scrum framework</li>
      </ul>
    </div>

    <!-- Technical Support Advisor -->
    <div class="entry">
      <div class="entry-header">
        <span class="role-title">Technical Support Advisor</span>
        <span class="entry-date">08/2022 – 10/2022</span>
      </div>
      <div class="sub-header">
        <span class="company">Kelly Services</span>
        <span class="location">Toronto, Canada</span>
      </div>
      <div class="entry-desc">Followed documentation and training materials to diagnose, resolve, and escalate customer calls when necessary</div>
      <ul class="bullets">
        <li>Logged all the call activity into an online technical support database and provided documented information to the knowledge base</li>
        <li>Assisted with the backup of the device before transferring data to a new device and troubleshooting any issues that may arise during the process</li>
      </ul>
    </div>

    <!-- Software Application Developer -->
    <div class="entry" style="margin-bottom: 0;">
      <div class="entry-header">
        <span class="role-title">Software Application Developer</span>
        <span class="entry-date">06/2018 – 12/2018</span>
      </div>
      <div class="sub-header">
        <span class="company">Siyana Info Solutions</span>
        <span class="location">Ahmedabad, India</span>
      </div>
      <div class="entry-desc">Worked as an Android Developer (Intern) and gained hands-on experience in developing mobile applications using Java and Android Studio</div>
      <ul class="bullets">
        <li>Improved designing skills of an application using Adobe XD software</li>
        <li>Learned RestApi in Android application development to integrate features such as fetching real-time information, sending/receiving data to/from server databases using Retrofit library</li>
        <li>Managed and stored data efficiently, utilizing SQL for local data storage and retrieval, and Firebase for real-time data synchronization and user authentication</li>
      </ul>
    </div>
  </div>
</div>

<!-- PAGE 2 -->
<div class="page">
  <div class="section">
    <div class="section-title">Projects</div>

    <!-- Cineplex -->
    <div class="entry">
      <div class="entry-header">
        <span class="role-title">Cineplex</span>
        <span class="entry-date">02/2023 – 03/2023</span>
      </div>
      <div class="sub-header">
        <span class="company">FDM Group Training Project</span>
      </div>
      <div class="entry-desc">Worked on a Selenium cucumber-based project focused on testing the Cineplex website</div>
      <ul class="bullets">
        <li>Implemented test automation using Selenium WebDriver and Cucumber frameworks</li>
        <li>Worked on comprehensive test scenarios using the Gherkin syntax, which contains various functionalities such as buying gift cards, getting movie details, getting a VIP food menu, and watching the trailer of a new movie</li>
      </ul>
    </div>

    <!-- CookBook -->
    <div class="entry">
      <div class="entry-header">
        <span class="role-title">CookBook</span>
        <span class="entry-date">06/2021 – 08/2021</span>
      </div>
      <div class="sub-header">
        <span class="company">Cegep De La Gaspesie et Des Ils - Project</span>
      </div>
      <div class="entry-desc">Developed an Android-based application to provide various types of recipes from different chefs</div>
      <ul class="bullets">
        <li>Implemented features such as create, read, update, and delete using CRUD operations</li>
        <li>Implemented an application in two languages, English and French, which serves the purpose of enhancing user accessibility and expanding the reach of the Android Application</li>
      </ul>
    </div>

    <!-- AllianceFrancaise -->
    <div class="entry">
      <div class="entry-header">
        <span class="role-title">AllianceFrancaise</span>
        <span class="entry-date">01/2021 – 05/2021</span>
      </div>
      <div class="sub-header">
        <span class="company">Cegep De La Gaspesie et Des Ils - Project</span>
      </div>
      <div class="entry-desc">Developed an Android-based application to provide different ways of learning French</div>
      <ul class="bullets">
        <li>Implemented different levels of learning the French language, such as beginner, intermediate, and advanced levels, by utilizing Java and XML in Android Studio</li>
        <li>Worked with Firebase database to handle the data storage and used some popular libraries such as Picasso for loading images and Android Jetpack for navigation</li>
      </ul>
    </div>
  </div>

  <div class="section">
    <div class="section-title">Education</div>

    <div class="entry">
      <div class="entry-header">
        <span class="role-title">Post Graduation Diploma</span>
        <span class="entry-date">01/2020 – 08/2021</span>
      </div>
      <div class="sub-header">
        <span class="company">Cégep de la Gaspésie et des Îles</span>
        <span class="location">Montreal, Canada</span>
      </div>
      <div class="entry-desc"><strong>Major:</strong> Mobile Application Development</div>
    </div>

    <div class="entry">
      <div class="entry-header">
        <span class="role-title">Bachelor's of Engineering</span>
        <span class="entry-date">06/2015 – 05/2019</span>
      </div>
      <div class="sub-header">
        <span class="company">Gujarat Technological University</span>
        <span class="location">Ahmedabad, India</span>
      </div>
      <div class="entry-desc"><strong>Major:</strong> Computer Engineering</div>
    </div>
  </div>

  <div class="section">
    <div class="section-title">Skills</div>
    <div class="skills-grid">
      <div class="skills-col">
        <ul>
          <li>Java Core Fundamentals</li>
          <li>TOSCA</li>
          <li>Agile Project Management</li>
          <li>Firebase database</li>
        </ul>
      </div>
      <div class="skills-col">
        <ul>
          <li>PostgreSQL & SQL</li>
          <li>Informatica IDMC</li>
          <li>UNIX</li>
          <li>Professional Skills</li>
        </ul>
      </div>
      <div class="skills-col">
        <ul>
          <li>Selenium and Cucumber</li>
          <li>GitHub Copilot (orQEstra)</li>
          <li>API Testing</li>
          <li>Android</li>
        </ul>
      </div>
    </div>
  </div>

  <div class="section" style="margin-bottom: 0;">
    <div class="section-title">Certificates</div>
    <div class="certs-grid">
      <div>
        <div class="cert-item">
          <a class="cert-header" href="http://verify.skilljar.com/c/wa9rj8sc7swr" target="_blank">
            <span>Tricentis Certificate</span>
            <svg viewBox="0 0 24 24"><path d="M10 13a5 5 0 0 0 7.54.54l3-3a5 5 0 0 0-7.07-7.07l-1.72 1.71"/><path d="M14 11a5 5 0 0 0-7.54-.54l-3 3a5 5 0 0 0 7.07 7.07l1.71-1.71"/></svg>
          </a>
          <div class="cert-name">Tricentis Tosca Fundamentals - Automating Web application testing (AS1)</div>
        </div>
        <div class="cert-item">
          <a class="cert-header" href="http://verify.skilljar.com/c/aihm9tku6bwo" target="_blank">
            <span>Tricentis Certificate</span>
            <svg viewBox="0 0 24 24"><path d="M10 13a5 5 0 0 0 7.54.54l3-3a5 5 0 0 0-7.07-7.07l-1.72 1.71"/><path d="M14 11a5 5 0 0 0-7.54-.54l-3 3a5 5 0 0 0 7.07 7.07l1.71-1.71"/></svg>
          </a>
          <div class="cert-name">Tricentis Tosca Deep Dive - Structuring your test cases and test data (TDS1)</div>
        </div>
        <div class="cert-item">
          <a class="cert-header" href="https://www.linkedin.com/feed/update/urn:li:activity:6899498742861352960/" target="_blank">
            <span>LinkedIn Certificate</span>
            <svg viewBox="0 0 24 24"><path d="M10 13a5 5 0 0 0 7.54.54l3-3a5 5 0 0 0-7.07-7.07l-1.72 1.71"/><path d="M14 11a5 5 0 0 0-7.54-.54l-3 3a5 5 0 0 0 7.07 7.07l1.71-1.71"/></svg>
          </a>
          <div class="cert-name">Java 8 Essential Training</div>
        </div>
      </div>
      <div>
        <div class="cert-item">
          <a class="cert-header" href="http://verify.skilljar.com/c/ff78hitecv52" target="_blank">
            <span>Tricentis Certificate</span>
            <svg viewBox="0 0 24 24"><path d="M10 13a5 5 0 0 0 7.54.54l3-3a5 5 0 0 0-7.07-7.07l-1.72 1.71"/><path d="M14 11a5 5 0 0 0-7.54-.54l-3 3a5 5 0 0 0 7.07 7.07l1.71-1.71"/></svg>
          </a>
          <div class="cert-name">Tricentis Tosca Fundamentals - Optimizing test automation with centralized test data (AS2)</div>
        </div>
        <div class="cert-item">
          <a class="cert-header" href="http://verify.skilljar.com/c/jrz9yiemsoqw" target="_blank">
            <span>Tricentis Certificate</span>
            <svg viewBox="0 0 24 24"><path d="M10 13a5 5 0 0 0 7.54.54l3-3a5 5 0 0 0-7.07-7.07l-1.72 1.71"/><path d="M14 11a5 5 0 0 0-7.54-.54l-3 3a5 5 0 0 0 7.07 7.07l1.71-1.71"/></svg>
          </a>
          <div class="cert-name">Tricentis Tosca Deep Dive - Managing your stateful data (TDS2)</div>
        </div>
      </div>
    </div>
  </div>
</div>

</body>
</html>
"""

html_path = "/tmp/resume.html"
with open(html_path, "w") as f:
    f.write(html_content)

out_pdf = "public/Tejas_Patel_Resume.pdf"
subprocess.run([
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "--headless=new",
    "--disable-gpu",
    "--no-pdf-header-footer",
    f"--print-to-pdf={out_pdf}",
    html_path
], check=True)

# Also copy to dist/client/Tejas_Patel_Resume.pdf and ../TejasPatel_Resume.pdf
import shutil
shutil.copyfile(out_pdf, "dist/client/Tejas_Patel_Resume.pdf")
shutil.copyfile(out_pdf, "../TejasPatel_Resume.pdf")
print("Successfully generated and updated resume PDFs!")
