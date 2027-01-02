<?php
if(!defined('DIST')) define('DIST','direct');
$taza_qa_archive = DIST==='direct'?'taza-index-charts.zip':'taza-index-charts-wordpress-org.zip';
define( 'WP_HTTP_BLOCK_EXTERNAL', true );
define( 'DISABLE_WP_CRON', true );
require '/wordpress/wp-load.php';
require_once ABSPATH . 'wp-admin/includes/admin.php';
require_once ABSPATH . 'wp-admin/includes/plugin.php';
require_once ABSPATH . 'wp-admin/includes/file.php';
wp_set_current_user( 1 );
define('QA_RESULT','/qa/front.log');
function note( $s ) { file_put_contents( QA_RESULT, $s . "\n", FILE_APPEND ); }
function expect( $v, $context ) {
 if (is_wp_error($v)) $context .= ' '.$v->get_error_message();
 if (!$v || is_wp_error($v)) { note('FAIL '.$context);throw new RuntimeException( $context ); }
}
file_put_contents( QA_RESULT, 'WordPress '.get_bloginfo('version').' PHP '.PHP_VERSION."\n" );
expect(WP_Filesystem(),'FS');
expect(unzip_file('/qa/'.$taza_qa_archive,WP_PLUGIN_DIR.'/'),'unzip');
$p='taza-index-charts/taza-index-charts.php';
expect(file_exists(WP_PLUGIN_DIR.'/'.$p),'file');
$plugins=get_plugins();expect(isset($plugins[$p])&&$plugins[$p]['Version']==='1.0.0','discover');
$result=activate_plugin($p);if(is_wp_error($result))expect($result,'activate');
expect(is_plugin_active($p),'active');
expect(('direct'===DIST)===(!empty($plugins[$p]['UpdateURI'])),'Update URI');
note('PASS ZIP installation, discovery and activation');
do_action('init');
expect(shortcode_exists('taza_index'),'registered');
expect(!is_admin() && !function_exists('TazaResearch\IndexCharts\settings_page'),'admin code excluded');
wp_set_current_user(0);
$requests = array();
add_filter('pre_http_request',static function($result,$args,$url)use(&$requests){$requests[]=$url;return new WP_Error('disabled');},1,3);
$template = '<!-- wp:shortcode -->[taza_index series="affordability" mode="image" credit="text"]<!-- /wp:shortcode -->';
$local = apply_filters('the_content',$template);
expect(false===strpos($local,'<img')&&false===strpos($local,'<a '),'private mode');
update_option('taza_index_charts_allow_media','1');
$image = apply_filters('the_content',$template);
expect(false!==strpos($image,'/dubai-affordability-index/chart.png') && false===strpos($image,'<a '),'image with text');
$frame = apply_filters('the_content',str_replace(array('image','credit="text"'),array('frame','credit="link"'),$template));
expect(false!==strpos($frame,'/dubai-affordability-index/embed.html') && 3===substr_count($frame,'<a '),'frame plus links');
expect(empty($requests),'HTTP on front');
note('PASS anonymous front end, block rendering via the_content, no admin function, local guard, remote image, iframe, link counts, zero WP HTTP calls');
