import React from 'react';
import clsx from 'clsx';
import Link from '@docusaurus/Link';
import useDocusaurusContext from '@docusaurus/useDocusaurusContext';
import Layout from '@theme/Layout';
import styles from './styles.module.css';

function HomepageHeader() {
  const {siteConfig} = useDocusaurusContext();
  return (
    <header className={clsx('hero hero--primary', styles.heroBanner)}>
      <div className="container">
        <h1 className="hero__title">{siteConfig.title}</h1>
        <p className="hero__subtitle">{siteConfig.tagline}</p>
        <div className={styles.buttons}>
          <Link
            className="button button--secondary button--lg"
            to="/docs/intro">
            Read the Book - 5min ⏱️
          </Link>
        </div>
      </div>
    </header>
  );
}

export default function Home(): JSX.Element {
  const {siteConfig} = useDocusaurusContext();
  return (
    <Layout
      title={`Hello from ${siteConfig.title}`}
      description="Description will go into a meta tag in <head />">
      <HomepageHeader />
      <main>
        <section className={styles.features}>
          <div className="container">
            <div className="row">
              <div className="col col--4">
                <h3>Complete Guide</h3>
                <p>Your comprehensive journey through AI-Spec Driven approaches to humanoid robotics.</p>
              </div>
              <div className="col col--4">
                <h3>Practical Examples</h3>
                <p>Real-world implementations with ROS 2, AI agents, and humanoid robot modeling.</p>
              </div>
              <div className="col col--4">
                <h3>Advanced Topics</h3>
                <p>Dive deep into advanced integration techniques and cutting-edge robotics concepts.</p>
              </div>
            </div>
          </div>
        </section>
      </main>
    </Layout>
  );
}