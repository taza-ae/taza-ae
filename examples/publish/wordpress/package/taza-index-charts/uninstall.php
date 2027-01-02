<?php
/**
 * Delete the single local option on uninstall.
 *
 * @package TazaIndexCharts
 */

defined( 'WP_UNINSTALL_PLUGIN' ) || exit;

delete_option( 'taza_index_charts_allow_media' );
