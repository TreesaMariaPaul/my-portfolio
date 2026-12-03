

const pictures = [
  {
    id: 1,
    title: "Portfolio Website Architecture",
    image: "/images/system_architecture.png",
    description:
      "This diagram illustrates how the React frontend, Django backend, PostgreSQL database, and contact email service work together in my portfolio website.",
  },
  {
    id: 2,
    title: "Portfolio Website System Flow",
    image: "/images/system_flow_diagram.png",
    description:
      "This diagram shows the main visitor journey through the portfolio, including viewing information, reading blog posts, browsing the gallery, and submitting the contact form.",
  },
  {
    id: 3,
    title: "Portfolio Website Data Flow",
    image: "/images/data_flow_diagram_level_0.png",
    description:
      "This diagram illustrates how information moves between the visitor, portfolio backend, database, and email service when users view content or send a message.",
  },
  {
    id: 4,
    title: "Software Development Life Cycle",
    image: "/images/software_development_life_cycle.png",
    description:
      "The Software Development Life Cycle outlines the main stages of software development, from requirements analysis and design to implementation, testing, deployment, and maintenance.",
  },
  {
    id: 5,
    title: "Portfolio Website Use Case Diagram",
    image: "/images/uml_use_case_diagram.png",
    description:
      "This use case diagram summarises the main actions available to a visitor, such as viewing portfolio details, reading blog posts, browsing the gallery, and sending a message.",
  },
  {
    id: 6,
    title: "Portfolio Website Class Diagram",
    image: "/images/uml_class_diagram.png",
    description:
      "This simplified class diagram presents example data entities for the portfolio, such as blog posts, contact messages, and an administrator account, along with their attributes.",
  },
  {
    id: 7,
    title: "Agile Development Process",
    image: "/images/agile_development_process.png",
    description:
      "The Agile process uses short development cycles to plan, build, test, review, and improve features. This approach supports regular feedback and incremental development.",
  },
  {
    id: 8,
    title: "Portfolio Website Technology Stack",
    image: "/images/technology_stack.png",
    description:
      "This image presents the main technologies used in the portfolio: React for the frontend, Django for the backend, PostgreSQL for data storage, and GitHub for version control.",
  },
  {
    id: 9,
    title: "Software Evolution",
    image: "/images/software_evolution.png",
    description:
      "Software evolution describes how an application changes after its initial release through new features, improvements, bug fixes, and ongoing maintenance.",
  },
];

function PictureGallery() {
  return (
    <main className="gallery-page">
      <header className="gallery-header">
        <span className="gallery-label">SOFTWARE ENGINEERING</span>

        <h1>
          Picture <span>Gallery</span>
        </h1>

        <p>
          A collection of diagrams exploring my portfolio website,
          system design, and software engineering concepts.
        </p>
      </header>

      <section className="picture-grid">
        {pictures.map((picture) => (
          <article className="picture-card" key={picture.id}>
            <img
              src={picture.image}
              alt={picture.title}
              loading="lazy"
            />

            <div className="picture-info">
              <h2>{picture.title}</h2>
              <p>{picture.description}</p>
            </div>
          </article>
        ))}
      </section>

      
    </main>
  );
}

export default PictureGallery;