// MyST plugin: put "Open in Colab" and "Open in Studio Lab" badges at the top
// of every notebook page. Each badge opens the .ipynb file in the
// GitHub repository, as the launch buttons of Jupyter Book 1 did.
// Enabled by `plugins` in myst.yml.
import path from 'node:path';

const REPOSITORY = 'chokkan/mlnote';
const BRANCH = 'main';

const BADGES = [
  {
    alt: 'Open In Colab',
    image: 'https://colab.research.google.com/assets/colab-badge.svg',
    url: (file) => `https://colab.research.google.com/github/${REPOSITORY}/blob/${BRANCH}/${file}`,
  },
  {
    alt: 'Open In Studio Lab',
    image: 'https://studiolab.sagemaker.aws/studiolab.svg',
    url: (file) => `https://studiolab.sagemaker.aws/import/github/${REPOSITORY}/blob/${BRANCH}/${file}`,
  },
];

function badgeParagraph(file) {
  const children = [];
  BADGES.forEach((badge, i) => {
    if (i > 0) children.push({ type: 'text', value: ' ' });
    children.push({
      type: 'link',
      url: badge.url(file),
      children: [{ type: 'image', url: badge.image, alt: badge.alt }],
    });
  });
  return { type: 'paragraph', children };
}

const launchBadgesTransform = {
  name: 'launch-badges',
  doc: 'Add badges to open each notebook in Google Colab and SageMaker Studio Lab.',
  stage: 'document',
  plugin: () => (tree, vfile) => {
    if (!vfile.path || path.extname(vfile.path) !== '.ipynb') return;
    // Path of the notebook in the repository (myst runs at the repository root).
    const file = path.relative(process.cwd(), vfile.path).split(path.sep).join('/');
    // The class is used by _static/custom.css to show the badges in the row
    // of the "Launch Kernel" button.
    tree.children.unshift({
      type: 'block',
      class: 'mlnote-launch-badges',
      children: [badgeParagraph(file)],
    });
  },
};

const plugin = {
  name: 'Launch badges for notebooks',
  transforms: [launchBadgesTransform],
};

export default plugin;
