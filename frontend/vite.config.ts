import { sveltekit } from '@sveltejs/kit/vite';
import { defineConfig } from 'vite';

export default defineConfig({
	plugins: [sveltekit()],
	server: {
		host: '0.0.0.0',
		hmr: {
			clientPort: 5000,
		},
		port: 5000,
		open: false,
		allowedHosts: ['frontend'],
	},
});
