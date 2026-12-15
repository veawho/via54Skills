import { h } from 'vue'
import type { Theme } from 'vitepress'
import { withBase } from 'vitepress'
import DefaultTheme from 'vitepress/theme'
import './custom.css'

export default {
  extends: DefaultTheme,
  Layout: () => {
    return h(DefaultTheme.Layout, null, {
      'nav-bar-title-before': () =>
        h('img', {
          class: 'v54-vp-logo',
          src: withBase('/favicon.svg'),
          alt: '',
          'aria-hidden': 'true',
          width: 24,
          height: 24,
        }),
    })
  },
} satisfies Theme
