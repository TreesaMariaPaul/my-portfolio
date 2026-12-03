const videos = [
  {
    id: 1,
    title: "Software Evolution",
    description:
      "An introduction to how software changes after release through maintenance, improvements, and adaptation to new requirements.",
    videoId: "d_fPBtK1PwM?si=bs5zzwlIVawcSlHQ",
  },
  {
    id: 2,
    title: "Software Development Life Cycle",
    description:
      "An overview of the main stages of software development, from requirements and design to testing and maintenance.",
    videoId: "SaCYkPD4_K0?si=66ypE1lrTUK954Pe",
  },
  {
    id: 3,
    title: "Software Design and Architecture",
    description:
      "An introduction to software design, architecture, and how developers organise systems into components.",
    videoId: "FLtqAi7WNBY?si=8WUPzTvsJic_4kGL",
  },
  {
    id: 4,
    title: "Git and Version Control",
    description:
      "A beginner-friendly explanation of how version control tracks code changes and supports collaboration.",
    videoId: "AB3J8ufDYHQ?si=nx5mQ4fxd97P_aBL",
  },
];

function VideoGallery() {
  return (
    <main className="video-gallery-page">
      <header className="gallery-header">
        <span className="gallery-label">SOFTWARE ENGINEERING</span>

        <h1>
          Video <span>Gallery</span>
        </h1>

        <p>
          Videos exploring software evolution, development practices, and
          software engineering concepts.
        </p>
      </header>

      <section className="video-grid">
        {videos.map((video) => (
          <article className="video-card" key={video.id}>
            <div className="video-frame">
              <iframe
                src={`https://www.youtube.com/embed/${video.videoId}`}
                title={video.title}
                loading="lazy"
                allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share"
                allowFullScreen
              />
            </div>

            <div className="video-info">
              <h2>{video.title}</h2>
              <p>{video.description}</p>
            </div>
          </article>
        ))}
      </section>
    </main>
  );
}

export default VideoGallery;
