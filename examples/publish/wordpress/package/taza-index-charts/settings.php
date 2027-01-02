<?php
/**
 * Local settings for Taza Index Charts.
 *
 * @package TazaIndexCharts
 */

namespace TazaResearch\IndexCharts;

defined( 'ABSPATH' ) || exit;

/**
 * Accept only the explicit checkbox value.
 *
 * @param mixed $value Submitted value.
 * @return string
 */
function sanitize_consent( $value ) {
	return '1' === $value ? '1' : '0';
}

/** Register the per-site setting with the core Settings API. */
function register_options() {
	register_setting(
		GROUP,
		SETTING,
		array(
			'type'              => 'string',
			'sanitize_callback' => __NAMESPACE__ . '\\sanitize_consent',
			'default'           => '0',
			'show_in_rest'      => false,
		)
	);
	if ( function_exists( 'wp_add_privacy_policy_content' ) ) {
		wp_add_privacy_policy_content(
			'Taza Index Charts',
			'<p>' . esc_html__( 'If we enable external charts, viewing a post with an embedded chart may connect your browser to taza.ae and its delivery network. They receive your IP address, request time and browser request headers, potentially including existing cookies subject to browser settings. We use these requests to display the chart. The plugin sends no account details and adds no tracking scripts.', 'taza-index-charts' ) . '</p>'
		);
	}
}

/** Add a settings page under Settings. */
function menu() {
	add_options_page( 'Taza Index Charts', 'Taza Index Charts', 'manage_options', SLUG, __NAMESPACE__ . '\\settings_page' );
}

/** Settings API handles capability, nonce and site-specific persistence on save. */
function settings_page() {
	if ( ! current_user_can( 'manage_options' ) ) {
		return;
	}
	?>
	<div class="wrap">
		<h1>Taza Index Charts</h1>
		<p><?php esc_html_e( 'The default shortcode adds a local explanation. It loads no external resources and displays no links.', 'taza-index-charts' ); ?></p>
		<p><code>[taza_index series="pressure"]</code></p>
		<h2><?php esc_html_e( 'External charts', 'taza-index-charts' ); ?></h2>
		<p><?php esc_html_e( 'With this option enabled, posts using the image or frame format load a chart from taza.ae. Frames include source links. The reader’s browser sends ordinary connection information, including IP address, time and request headers, to Taza and its delivery network. Browser settings may allow existing cookies. Review your privacy obligations and clear page caches after changing this setting.', 'taza-index-charts' ); ?></p>
		<p><a href="https://taza.ae/privacy/"><?php esc_html_e( 'Privacy policy', 'taza-index-charts' ); ?></a> · <a href="https://taza.ae/terms/#research-feeds"><?php esc_html_e( 'Service terms', 'taza-index-charts' ); ?></a></p>
		<form method="post" action="options.php">
			<?php settings_fields( GROUP ); ?>
			<input type="hidden" name="<?php echo esc_attr( SETTING ); ?>" value="0">
			<label><input type="checkbox" name="<?php echo esc_attr( SETTING ); ?>" value="1" <?php checked( get_option( SETTING, '0' ), '1' ); ?>>
				<?php esc_html_e( 'Allow editors to embed external Taza charts on this site.', 'taza-index-charts' ); ?>
			</label>
			<?php submit_button(); ?>
		</form>
		<h2><?php esc_html_e( 'Choose a shortcode', 'taza-index-charts' ); ?></h2>
		<p><?php esc_html_e( 'Use a Shortcode block. Choose text for a visible plain credit or link for clickable source and licensing links. The credit is optional and does not affect media. If you credit a graphic elsewhere, omit the credit attribute. Use summary to avoid external media. In feeds, only the explanatory caption is rendered.', 'taza-index-charts' ); ?></p>
		<table class="widefat striped">
			<thead><tr><th><?php esc_html_e( 'Series', 'taza-index-charts' ); ?></th><th><?php esc_html_e( 'Image with text credit', 'taza-index-charts' ); ?></th><th><?php esc_html_e( 'Frame with links', 'taza-index-charts' ); ?></th></tr></thead>
			<tbody>
			<?php foreach ( catalogue() as $key => $item ) : ?>
				<tr><th scope="row"><?php echo esc_html( $item['title'] ); ?></th>
					<td><code>[taza_index series="<?php echo esc_html( $key ); ?>" mode="image" credit="text"]</code></td>
					<td><code>[taza_index series="<?php echo esc_html( $key ); ?>" mode="frame" credit="link"]</code></td>
				</tr>
			<?php endforeach; ?>
			</tbody>
		</table>
	</div>
	<?php
}

add_action( 'admin_init', __NAMESPACE__ . '\\register_options' );
add_action( 'admin_menu', __NAMESPACE__ . '\\menu' );
