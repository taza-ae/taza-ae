<?php
/**
 * Plugin Name: Taza Index Charts
 * Description: Add a Dubai monthly index to a post with [taza_index]. Local explanations by default and optional charts with source notes.
 * Version: 1.0.0
 * Requires at least: 6.5
 * Requires PHP: 7.4
 * Author: Taza Research
 * Author URI: https://taza.ae/research/
 * License: GPL-2.0-or-later
 * License URI: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
 * Text Domain: taza-index-charts
 *
 * @package TazaIndexCharts
 */

namespace TazaResearch\IndexCharts;

defined( 'ABSPATH' ) || exit;

const SETTING = 'taza_index_charts_allow_media';
const GROUP   = 'taza_index_charts';
const SLUG    = 'taza-index-charts';

/**
 * Public series keys and source notices. Never interpolate a publisher-supplied URL.
 *
 * @return array
 */
function catalogue() {
	return array(
		'pressure'      => array(
			'slug'     => 'dubai-rental-pressure-index',
			'title'    => __( 'Dubai rental pressure', 'taza-index-charts' ),
			'summary'  => __( 'The gap in percentage points compares three-month rent growth on renewals with growth on new leases. It cannot tell you which lease costs less.', 'taza-index-charts' ),
			'provider' => __( 'Dubai Data and Statistics Establishment, Ejari rent indices.', 'taza-index-charts' ),
		),
		'affordability' => array(
			'slug'     => 'dubai-affordability-index',
			'title'    => __( 'Dubai rent affordability', 'taza-index-charts' ),
			'summary'  => __( 'The model compares rent for a one-bedroom apartment with a reference income. Spending 30% of pay on rent is an illustrative budget.', 'taza-index-charts' ),
			'provider' => __( 'Dubai Data and Statistics Establishment and Dubai Land Department, Ejari.', 'taza-index-charts' ),
		),
		'costs'         => array(
			'slug'     => 'dubai-cost-of-living-index',
			'title'    => __( 'Dubai cost of living', 'taza-index-charts' ),
			'summary'  => __( 'The household basket combines rent indices with other consumer prices. Rent replaces the housing division, so separate utility bills are excluded.', 'taza-index-charts' ),
			'provider' => __( 'Dubai Data and Statistics Establishment, consumer prices and residential rent indices.', 'taza-index-charts' ),
		),
		'supply'        => array(
			'slug'     => 'dubai-housing-supply-monitor',
			'title'    => __( 'Dubai housing supply monitor', 'taza-index-charts' ),
			'summary'  => __( 'Registered project units include non-residential space. A recorded completion date does not establish handover, occupancy or the net change in available housing.', 'taza-index-charts' ),
			'provider' => __( 'Dubai Land Department, Real Estate Projects register via Dubai Data.', 'taza-index-charts' ),
		),
		'yield'         => array(
			'slug'     => 'dubai-net-yield-index',
			'title'    => __( 'Dubai net rental yield', 'taza-index-charts' ),
			'summary'  => __( 'The city model deducts a fixed service charge. It excludes vacancy, repairs, management, finance and purchase costs. Individual yields vary.', 'taza-index-charts' ),
			'provider' => __( 'Taza city aggregates from Dubai Land Department open data.', 'taza-index-charts' ),
		),
	);
}

/**
 * Render a fixed set of credits. A text credit includes readable source addresses.
 *
 * @param array  $item One of the known series.
 * @param string $kind The editor's explicit credit choice.
 * @return string
 */
function caption( $item, $kind ) {
	if ( 'none' === $kind ) {
		return '';
	}
	$refs = array(
		'https://taza.ae/research/studies/' . $item['slug'] . '/' => 'Taza Research',
		'https://creativecommons.org/licenses/by/4.0/' => 'CC BY 4.0',
		'https://github.com/taza-ae/' . $item['slug'] . '/blob/main/NOTICE.md' => __( 'Data terms and source notes', 'taza-index-charts' ),
	);
	$labels = array();
	foreach ( $refs as $url => $label ) {
		$labels[] = 'link' === $kind
			? '<a href="' . esc_url( $url ) . '">' . esc_html( $label ) . '</a>'
			: esc_html( $label . ' (' . $url . ')' );
	}
	return '<small>' . esc_html__( 'Chart and analysis ©', 'taza-index-charts' ) . ' ' . $labels[0] . ' · ' . $labels[1] . '. ' .
		esc_html__( 'Data from', 'taza-index-charts' ) . ' ' . esc_html( $item['provider'] ) . ' ' . $labels[2] . '</small>';
}

/**
 * Return a shortcode without side effects. No enclosed content is executed.
 *
 * @param array|string $atts Shortcode attributes.
 * @return string
 */
function render( $atts = array() ) {
	$atts = shortcode_atts(
		array(
			'series' => 'pressure',
			'mode'   => 'summary',
			'credit' => 'none',
		),
		$atts
	);
	$all  = catalogue();
	if ( ! is_string( $atts['series'] ) || ! isset( $all[ $atts['series'] ] ) ||
		! in_array( $atts['mode'], array( 'summary', 'image', 'frame' ), true ) ||
		! in_array( $atts['credit'], array( 'none', 'text', 'link' ), true ) ) {
		return '';
	}
	$item   = $all[ $atts['series'] ];
	$mode   = $atts['mode'];
	$credit = $atts['credit'];
	$media  = '';
	if ( 'summary' !== $mode && 'none' !== $credit && '1' === (string) get_option( SETTING, '0' ) && ! is_feed() ) {
		$base = 'https://taza.ae/research/desk/' . $item['slug'] . '/';
		if ( 'image' === $mode ) {
			/* translators: %s: series name. */
			$alt   = sprintf( __( '%s. Monthly chart. For dates and values see the original study.', 'taza-index-charts' ), $item['title'] );
			$media = '<img src="' . esc_url( $base . 'chart.png' ) . '" alt="' . esc_attr( $alt ) . '" loading="lazy" decoding="async" referrerpolicy="no-referrer" style="display:block;width:100%;height:auto">';
		} else {
			$media = '<iframe src="' . esc_url( $base . 'embed.html' ) . '" title="' . esc_attr( $item['title'] ) . '" loading="lazy" height="760" referrerpolicy="no-referrer" sandbox="allow-popups allow-popups-to-escape-sandbox" style="display:block;width:100%;border:0"></iframe>';
		}
	}
	$text = '<strong>' . esc_html( $item['title'] ) . '</strong><br>' . esc_html( $item['summary'] );
	$note = caption( $item, $credit );
	if ( '' !== $note ) {
		$text .= '<br>' . $note;
	}
	return '<figure class="taza-index-charts" style="overflow-wrap:anywhere">' . $media . '<figcaption>' . $text . '</figcaption></figure>';
}

/** Register on init so translations remain lazy. Respect existing shortcode owners. */
function register_shortcode() {
	if ( ! shortcode_exists( 'taza_index' ) ) {
		add_shortcode( 'taza_index', __NAMESPACE__ . '\\render' );
	}
}

add_action( 'init', __NAMESPACE__ . '\\register_shortcode' );
if ( is_admin() ) {
	require_once __DIR__ . '/settings.php';
}
